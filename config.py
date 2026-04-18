import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration"""
    DEBUG = os.getenv("DEBUG", "False") == "True"
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    
    # Database
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///./ai_governance.db"
    )
    
    # JWT
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "dev-secret-key-change-in-production"
    )
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))
    
    # API
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 8000))
    
    # Monitoring thresholds
    BIAS_THRESHOLD = 0.15
    DRIFT_THRESHOLD = 0.15
    
    # Model
    MODEL_VERSION = "v1.0"
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    ENVIRONMENT = "development"

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    ENVIRONMENT = "production"
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/ai_governance")

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    ENVIRONMENT = "testing"
    DATABASE_URL = "sqlite:///./test.db"
    ACCESS_TOKEN_EXPIRE_MINUTES = 1

# Select config based on environment
CONFIG_BY_ENVIRONMENT = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig
}

def get_config():
    """Get configuration based on ENVIRONMENT variable"""
    env = os.getenv("ENVIRONMENT", "development")
    return CONFIG_BY_ENVIRONMENT.get(env, DevelopmentConfig)

# Current config
config = get_config()
