from src.database import results_collection


async def get_user_progress_summary(user_id: str) -> dict:
    pipeline = [
        {"$match": {"user_id": user_id}},
        {"$sort": {"submitted_at": -1}},
        {
            "$group": {
                "_id": None,
                "total_attempts": {"$sum": 1},
                "average_percentage": {"$avg": "$percentage"},
                "best_percentage": {"$max": "$percentage"},
                "last_attempt": {"$first": "$$ROOT"},
                "attempts": {"$push": "$$ROOT"}
            }
        },
        {
            "$project": {
                "total_attempts": 1,
                "average_percentage": {"$round": ["$average_percentage", 1]},
                "best_percentage": {"$round": ["$best_percentage", 1]},
                "recent_attempts": {"$slice": ["$attempts", 10]},  # last 10
            }
        }
    ]

    result = await results_collection.aggregate(pipeline).to_list(1)
    if not result:
        return {
            "total_attempts": 0,
            "average_percentage": 0,
            "best_percentage": 0,
            "recent_attempts": []
        }

    return result[0]