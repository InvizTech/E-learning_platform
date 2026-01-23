from fastapi import APIRouter, Depends, HTTPException
from src.users.schemas import UserRead
from src.dependencies import get_current_user
from src.database import users_collection

router = APIRouter()


@router.get("/me", response_model=UserRead)
async def get_my_profile(current_user: dict = Depends(get_current_user)):
    return {
        "id": current_user["id"],
        "email": current_user["email"],
        "name": current_user["name"],
        "gender": current_user["gender"],
        "role": current_user.get("role", "student")
    }