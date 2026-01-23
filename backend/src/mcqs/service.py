from datetime import datetime
from src.database import mcqs_collection, results_collection
from src.mcqs.schemas import QuizSubmission


async def list_all_mcqs():
    cursor = mcqs_collection.find({}, {"_id": 0})
    return await cursor.to_list(length=None)


async def process_quiz_submission(user: dict, sub: QuizSubmission) -> dict:
    score = 0
    total = len(sub.answers)

    for qid, selected_id in sub.answers.items():
        q = await mcqs_collection.find_one({"id": qid}, {"correct_option_id": 1})
        if q and q.get("correct_option_id") == selected_id:
            score += 1

    percentage = round((score / total * 100) if total > 0 else 0, 2)

    result_doc = {
        "user_id": user["id"],
        "user_name": user.get("name", "Unknown"),
        "gender": user.get("gender", "unknown"),
        "score": score,
        "total": total,
        "percentage": percentage,
        "submitted_at": datetime.utcnow(),
        "answers_given": sub.answers,
    }

    await results_collection.insert_one(result_doc)

    return {
        "message": "Quiz submitted",
        "score": score,
        "total": total,
        "percentage": percentage
    }