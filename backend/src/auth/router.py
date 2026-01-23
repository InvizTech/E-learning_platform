import random
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from src.auth.schemas import RegisterIn, Token, LoginIn
from src.auth.service import register_user, create_token
from src.database import users_collection
from src.core.security import verify_password


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=201)
async def register(user: RegisterIn):
    created = await register_user(user)
    if not created:
        raise HTTPException(status_code=400, detail="Email already exists")
    return {"message": "Registered successfully", "user_id": created["id"]}


@router.post("/login", response_model=Token)
async def login(form: LoginIn):
    # Step 1: Verify the puzzle answer first
    try:
        a_str, op, b_str = form.puzzle_id.split("_")
        a = int(a_str)
        b = int(b_str)
    except (ValueError, AttributeError):
        raise HTTPException(status_code=400, detail="Invalid puzzle format")

    expected_answer = None
    if op == "+":
        expected_answer = a + b
    elif op == "-":
        expected_answer = a - b
    elif op == "×":
        expected_answer = a * b
    else:
        raise HTTPException(status_code=400, detail="Unknown operator in puzzle")

    if form.puzzle_answer != expected_answer:
        raise HTTPException(
            status_code=400,
            detail="Incorrect puzzle answer – please prove you're not a robot"
        )

    # Step 2: Normal login check
    user = await users_collection.find_one({"email": form.email})
    if not user or not verify_password(form.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Success → create token
    token = create_token(user)
    return {"access_token": token}


@router.get("/puzzle")
async def generate_math_puzzle():
    """
    Returns a random simple math puzzle for anti-bot check
    """
    a = random.randint(2, 20)
    b = random.randint(2, 15)
    operator = random.choice(["+", "-", "×"])

    # Ensure positive result for subtraction
    if operator == "-" and a < b:
        a, b = b, a

    if operator == "+":
        answer = a + b
        question = f"What is {a} + {b}?"
    elif operator == "-":
        answer = a - b
        question = f"What is {a} - {b}?"
    else:  # ×
        answer = a * b
        question = f"What is {a} × {b}?"

    puzzle_id = f"{a}_{operator}_{b}"

    return {
        "question": question,
        "puzzle_id": puzzle_id
        # Note: We don't send the answer — frontend sends it back for verification
    }