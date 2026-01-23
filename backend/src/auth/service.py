import uuid
from datetime import datetime
from src.database import users_collection
from src.core.security import get_password_hash, create_access_token
from src.auth.schemas import RegisterIn


async def register_user(data: RegisterIn) -> dict | None:
    if await users_collection.find_one({"email": data.email}):
        return None

    doc = {
        "id": str(uuid.uuid4()),
        "email": data.email,
        "name": data.name,
        "gender": data.gender,
        "hashed_password": get_password_hash(data.password),
        "role": "student",
        "created_at": datetime.utcnow(),
    }

    await users_collection.insert_one(doc)
    return doc


async def create_token(user: dict) -> str:
    return create_access_token({"sub": user["id"], "role": user["role"]})