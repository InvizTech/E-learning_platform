from fastapi import APIRouter, Depends, HTTPException
from src.mcqs.schemas import MCQOut, QuizSubmission
from src.mcqs.service import list_all_mcqs, process_quiz_submission
from src.dependencies import get_current_user

router = APIRouter()


@router.get("/", response_model=list[MCQOut])
async def get_mcqs():
    mcqs = await list_all_mcqs()
    return mcqs


@router.post("/submit")
async def submit_quiz(
    submission: QuizSubmission,
    current_user: dict = Depends(get_current_user)
):
    if not submission.answers:
        raise HTTPException(400, "No answers submitted")

    result = await process_quiz_submission(current_user, submission)
    return result