from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.stats import StatsResponse

stat_router = APIRouter()

@stat_router.get("/stats/summary")
def get_stats_summary(db: Session = Depends(get_db)):
    # Example aggregate data, replace with actual logic to calculate these values
    total_members = 42
    active_today = 8
    revenue_this_month = 3200
    classes_today = 5

    return {
        "total_members": total_members,
        "active_today": active_today,
        "revenue_this_month": revenue_this_month,
        "classes_today": classes_today
    }
