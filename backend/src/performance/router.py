from fastapi import APIRouter, Depends

from src.performance.service import get_user_progress_summary
from src.dependencies import get_current_user

router = APIRouter()


@router.get("/my-summary")
async def user_progress(current_user: dict = Depends(get_current_user)):
    summary = await get_user_progress_summary(current_user["id"])
    return summary