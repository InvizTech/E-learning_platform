from pydantic import BaseModel
from typing import Optional


class AdminDashboardBase(BaseModel):
    total_users: int
    total_students: int
    total_admins: int


class AdminGenderStats(BaseModel):
    gender: str
    count: int
    average_percentage: Optional[float] = None


class AdminBasicStats(AdminDashboardBase):
    gender_breakdown: list[AdminGenderStats]