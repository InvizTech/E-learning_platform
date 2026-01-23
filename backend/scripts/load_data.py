import asyncio
import json
from pathlib import Path

from src.database import mcqs_collection, users_collection
from src.core.logging import logger


async def load_mcqs():
    file = Path(__file__).parent.parent.parent / "data" / "mcqs.json"
    if not file.exists():
        logger.error(f"mcqs.json not found at {file}")
        return

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    await mcqs_collection.delete_many({})
    if data:
        await mcqs_collection.insert_many(data)
        logger.info(f"Loaded {len(data)} MCQs")


async def load_users():  # optional — usually only admins via create_superuser
    file = Path(__file__).parent.parent.parent / "data" / "users.json"
    if not file.exists():
        return

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    await users_collection.delete_many({})
    if data:
        await users_collection.insert_many(data)
        logger.info(f"Loaded {len(data)} sample users")


if __name__ == "__main__":
    asyncio.run(load_mcqs())      # main purpose — load MCQs
    # asyncio.run(load_users())   # uncomment only for testing