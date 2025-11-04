from fastapi import APIRouter, Request, Depends, Query
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from typing import Optional, Dict, Any, List

from app.models.database import get_db
from app.models.statistics import Statistics

# Create main router
router = APIRouter()

# Templates
templates = Jinja2Templates(directory="templates")

# Dashboard HTML routes

@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})


@router.get("/client", response_class=HTMLResponse)
async def client_detail(request: Request):
    return templates.TemplateResponse("detail.html", {"request": request})


# Api routes JSON

@router.get("/statistics")
async def get_statistics(
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=100),
    klant: Optional[str] = Query(None),
    sort_field: Optional[str] = Query("Statistics_datum_en_tijd"),
    sort_direction: Optional[str] = Query("desc"),
    db: Session = Depends(get_db)
):
    # Build query
    stmt = select(Statistics)
    
    # Search filter
    if klant:
        stmt = stmt.where(Statistics.Klant.ilike(f"%{klant}%"))
    
    # Apply sorting
    if sort_field and hasattr(Statistics, sort_field):
        column = getattr(Statistics, sort_field)
        if sort_direction and sort_direction.lower() == 'desc':
            stmt = stmt.order_by(column.desc())
        else:
            stmt = stmt.order_by(column.asc())
    else:
        # Default sorting
        stmt = stmt.order_by(Statistics.Statistics_datum_en_tijd.desc())
    
    # Total count
    count_stmt = select(func.count()).select_from(Statistics)
    if klant:
        count_stmt = count_stmt.where(Statistics.Klant.ilike(f"%{klant}%"))
    total = db.execute(count_stmt).scalar() or 0
    
    # Apply pagination
    offset = (page - 1) * limit
    stmt = stmt.offset(offset).limit(limit)
    
    # Execute query and get results
    result = db.execute(stmt)
    statistics_list = result.scalars().all()
    
    # Convert to dictionaries
    data = []
    for stat in statistics_list:
        data.append(stat.to_dict())
    
    return {
        "data": data,
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit if total > 0 else 0,
        "sort_field": sort_field,
        "sort_direction": sort_direction
    }


@router.get("/statistics/{statistics_id}")
async def get_statistics_by_id(
    statistics_id: int,
    db: Session = Depends(get_db)
):
    # Get the statistics record
    stmt = select(Statistics).where(Statistics.statistics_id == statistics_id)
    result = db.execute(stmt)
    statistics = result.scalar_one_or_none()
    
    if statistics is None:
        return {"error": "Statistics record not found"}
    
    # Return the statistics data directly
    return statistics.to_dict()


# Export the router
api_router = router