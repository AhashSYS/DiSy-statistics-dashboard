import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


@dataclass
class AppSettings:
    """Application configuration with environment variable overrides"""
    title: str = "DiSy Statistics Viewer"
    host: str = field(default_factory=lambda: os.getenv("APP_HOST", "127.0.0.1"))
    port: int = field(default_factory=lambda: int(os.getenv("APP_PORT", "8080")))
    debug: bool = field(default_factory=lambda: os.getenv("APP_DEBUG", "true").lower() == "true")


# Global settings instance
app_settings = AppSettings()


def get_app_settings() -> AppSettings:
    """Get application configuration"""
    return app_settings
