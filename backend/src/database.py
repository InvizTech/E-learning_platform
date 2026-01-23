from motor.motor_asyncio import AsyncIOMotorClient
from src.config import settings


client = AsyncIOMotorClient(settings.MONGODB_URI)
db = client[settings.DB_NAME]

users_collection = db.users
mcqs_collection = db.mcqs
results_collection = db.results