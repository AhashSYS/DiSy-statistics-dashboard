import os
from dataclasses import dataclass, field
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


@dataclass
class DatabaseSettings:
    """Database configuration with environment variable overrides"""
    host: str = field(default_factory=lambda: os.getenv("DB_HOST", "localhost"))
    port: int = field(default_factory=lambda: int(os.getenv("DB_PORT", "3306")))
    user: str = field(default_factory=lambda: os.getenv("DB_USER", "root"))
    password: str = field(default_factory=lambda: os.getenv("DB_PASSWORD", ""))
    name: str = field(default_factory=lambda: os.getenv("DB_NAME", "analytics"))
    
    @property
    def url(self) -> str:
        """Generate SQLAlchemy database URL"""
        return f"mysql+pymysql://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"


@dataclass
class AppSettings:
    """Application configuration with environment variable overrides"""
    title: str = "DiSy Statistics Viewer"
    host: str = field(default_factory=lambda: os.getenv("APP_HOST", "127.0.0.1"))
    port: int = field(default_factory=lambda: int(os.getenv("APP_PORT", "8080")))
    debug: bool = field(default_factory=lambda: os.getenv("APP_DEBUG", "true").lower() == "true")


# Global settings instances
database_settings = DatabaseSettings()
app_settings = AppSettings()


def get_database_settings() -> DatabaseSettings:
    """Get database configuration"""
    return database_settings


def get_app_settings() -> AppSettings:
    """Get application configuration"""
    return app_settings
