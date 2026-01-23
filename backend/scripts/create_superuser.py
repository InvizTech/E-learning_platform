import asyncio
import uuid
from datetime import datetime

from src.database import users_collection
from src.core.security import get_password_hash
from src.config import settings


async def create_superuser():
    admin_email = input("Enter admin email: ").strip()
    admin_password = input("Enter admin password: ").strip()
    admin_name = input("Enter admin name: ").strip() or "Admin"

    existing = await users_collection.find_one({"email": admin_email})
    if existing:
        print("Admin with this email already exists.")
        return

    doc = {
        "id": str(uuid.uuid4()),
        "email": admin_email,
        "name": admin_name,
        "gender": "prefer_not_to_say",  # admin usually doesn't need gender
        "hashed_password": get_password_hash(admin_password),
        "role": "admin",
        "created_at": datetime.utcnow(),
    }

    await users_collection.insert_one(doc)
    print(f"Superuser created successfully: {admin_email}")


if __name__ == "__main__":
    asyncio.run(create_superuser())