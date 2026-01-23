from src.database import users_collection, results_collection


async def get_basic_admin_stats() -> dict:
    total_users = await users_collection.count_documents({})
    total_students = await users_collection.count_documents({"role": "student"})
    total_admins = await users_collection.count_documents({"role": "admin"})

    # Simple gender stats from users (not from results)
    gender_pipeline = [
        {"$match": {"role": "student"}},
        {"$group": {"_id": "$gender", "count": {"$sum": 1}}},
        {"$project": {"gender": "$_id", "count": 1, "_id": 0}}
    ]
    gender_stats = await users_collection.aggregate(gender_pipeline).to_list(None)

    return {
        "total_users": total_users,
        "total_students": total_students,
        "total_admins": total_admins,
        "gender_breakdown": gender_stats
    }