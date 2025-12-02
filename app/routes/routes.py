from fastapi import APIRouter, Request, Query
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import pymysql

# Create main router
router = APIRouter()

# Templates
templates = Jinja2Templates(directory="templates")

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "DiSy",
    "database": "disy_statistics"
}


def get_db_connection():
    """Get a database connection"""
    return pymysql.connect(**DB_CONFIG, cursorclass=pymysql.cursors.DictCursor)


# Dashboard HTML routes

@router.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})


@router.get("/client", response_class=HTMLResponse)
async def client_detail(request: Request):
    return templates.TemplateResponse("detail.html", {"request": request})


# API routes

@router.get("/statistics")
async def get_statistics(
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=100),
    sort_field: str = Query("Statistics_datum_en_tijd"),
    sort_direction: str = Query("desc"),
    klant: str = Query(None)
):
    """Get paginated statistics data"""
    
    # Whitelist of allowed sort fields to prevent SQL injection
    allowed_sort_fields = [
        "statistics_id", "Klant", "DatabaseVersie", "FrontendVersie",
        "Statistics_datum_en_tijd", "BackendType", "UserCount",
        "aantalArtsenMetRecenteBehandeling", "AccessVersion", "WindowsVersionDescription"
    ]
    
    if sort_field not in allowed_sort_fields:
        sort_field = "Statistics_datum_en_tijd"
    
    if sort_direction.lower() not in ["asc", "desc"]:
        sort_direction = "desc"
    
    offset = (page - 1) * limit
    
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            # Build the WHERE clause
            where_clause = ""
            params = []
            
            if klant:
                where_clause = "WHERE Klant LIKE %s"
                params.append(f"%{klant}%")
            
            # Get total count
            count_sql = f"SELECT COUNT(*) as total FROM tblStatistics {where_clause}"
            cursor.execute(count_sql, params)
            total = cursor.fetchone()["total"]
            
            # Get paginated data
            data_sql = f"""
                SELECT 
                    statistics_id,
                    aantalArtsenMetRecenteBehandeling,
                    Klant,
                    DatabaseVersie,
                    FrontendVersie,
                    AccessVersion,
                    WindowsVersionDescription,
                    UserCount,
                    BackendType,
                    Statistics_datum_en_tijd,
                    IPAddress,
                    SQLServerVersion,
                    SpecialismeCount,
                    VerwijzingCount365
                FROM tblStatistics
                {where_clause}
                ORDER BY {sort_field} {sort_direction}
                LIMIT %s OFFSET %s
            """
            params.extend([limit, offset])
            cursor.execute(data_sql, params)
            rows = cursor.fetchall()
            
            # Convert datetime objects to strings
            for row in rows:
                if row.get("Statistics_datum_en_tijd"):
                    row["Statistics_datum_en_tijd"] = row["Statistics_datum_en_tijd"].isoformat()
            
            pages = (total + limit - 1) // limit  # Ceiling division
            
            return {
                "data": rows,
                "total": total,
                "page": page,
                "limit": limit,
                "pages": pages
            }
    finally:
        conn.close()


# Export the router
api_router = router


@router.get("/statistics/{id}")
async def get_statistic_by_id(id: int):
    """Get a single statistic record by ID"""
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT * FROM tblStatistics WHERE statistics_id = %s"
            cursor.execute(sql, [id])
            row = cursor.fetchone()
            
            if row is None:
                return JSONResponse(status_code=404, content={"error": "Record not found"})
            
            # Convert datetime objects to strings
            if row.get("Statistics_datum_en_tijd"):
                row["Statistics_datum_en_tijd"] = row["Statistics_datum_en_tijd"].isoformat()
            
            return row
    finally:
        conn.close()