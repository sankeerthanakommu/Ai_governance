from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, prediction, dashboard, alerts, reports
from config import config
import os
import logging

# Configure logging
logging.basicConfig(level=config.LOG_LEVEL)
logger = logging.getLogger(__name__)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Governance and Compliance Monitoring System",
    description="Monitor AI models for bias, drift, and compliance",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if config.DEBUG else ["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_dir = os.path.join(os.path.dirname(__file__), 'static')
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
    logger.info("✅ Static files mounted")

# Include routers
app.include_router(auth.router)
app.include_router(prediction.router)
app.include_router(dashboard.router)
app.include_router(alerts.router)
app.include_router(reports.router)

logger.info("✅ All routers registered")

@app.get("/")
async def root():
    """Redirect to home page."""
    return RedirectResponse(url="/dashboard")

@app.get("/api/status")
async def api_status():
    """API health check."""
    return {
        "status": "healthy",
        "service": "AI Governance System",
        "version": "1.0.0",
        "environment": config.ENVIRONMENT
    }

@app.on_event("startup")
async def startup_event():
    logger.info(f"🚀 Starting AI Governance System (Environment: {config.ENVIRONMENT})")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("🛑 Shutting down AI Governance System")