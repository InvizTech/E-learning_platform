from fastapi import APIRouter, Depends

from src.dependencies import get_current_admin
from src.admin.service import get_basic_admin_stats

router = APIRouter()


@router.get("/stats")
async def get_admin_stats(admin_user: dict = Depends(get_current_admin)):
    stats = await get_basic_admin_stats()
    return stats


@router.get("/status")
async def admin_status(admin_user: dict = Depends(get_current_admin)):
    return {
        "message": "Admin access granted",
        "email": admin_user["email"],
        "role": admin_user["role"]
    }