from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import get_app_settings
from app.routes.routes import api_router

# Get application settings
app_settings = get_app_settings()

# FastAPI app
app = FastAPI(
    title=app_settings.title,
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routes
app.include_router(api_router)


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=app_settings.host,
        port=app_settings.port,
        reload=app_settings.debug
    )
