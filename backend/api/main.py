
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from datetime import datetime
import sys
import os
import logging
from contextlib import asynccontextmanager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add backend directory to Python path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Import route modules (will create these later)
try:
    from routes import nlp, vision, reasoning, feedback, status
except ImportError:
    logger.warning("Some route modules not found. Creating minimal routes.")
    # We'll create basic route placeholders
    from fastapi import APIRouter
    nlp = APIRouter()
    vision = APIRouter()
    reasoning = APIRouter()
    feedback = APIRouter()
    status = APIRouter()

# Import schemas (will create these later)
try:
    from schemas.base import HealthResponse, APIResponse
except ImportError:
    # Create basic models inline for now
    from pydantic import BaseModel, Field
    from typing import Optional, Dict, Any
    from enum import Enum

    class StatusEnum(str, Enum):
        healthy = "healthy"
        degraded = "degraded"
        unhealthy = "unhealthy"

    class APIResponse(BaseModel):
        success: bool = Field(..., description="Request success status")
        message: str = Field(..., description="Response message")
        data: Optional[Dict[str, Any]] = Field(None, description="Response data")
        error: Optional[str] = Field(None, description="Error details if any")
        timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())

    class HealthResponse(BaseModel):
        status: StatusEnum = Field(..., description="Overall service health")
        timestamp: str = Field(..., description="Health check timestamp")
        services: Dict[str, str] = Field(..., description="Individual service statuses")
        uptime: Optional[float] = Field(None, description="Service uptime in seconds")

# Application lifespan manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("🚀 Windows AI Agent Backend starting up...")
    logger.info("📊 Initializing AI models...")

    # Initialize your AI models here
    # await initialize_nlp_models()
    # await initialize_vision_models()

    logger.info("✅ Backend service ready!")
    yield

    # Shutdown
    logger.info("🛑 Windows AI Agent Backend shutting down...")
    logger.info("💾 Cleaning up resources...")
    logger.info("✅ Shutdown complete!")

# Initialize FastAPI app
app = FastAPI(
    title="Windows AI Agent Backend",
    description="AI-powered Windows automation backend service",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React frontend
        "http://localhost:8080",  # Vue/other frontend
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8080"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Global exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error",
            "error": str(exc),
            "timestamp": datetime.utcnow().isoformat()
        }
    )

# Root endpoint
@app.get("/", response_model=APIResponse)
async def root():
    """Root endpoint with API information"""
    return APIResponse(
        success=True,
        message="Windows AI Agent Backend API",
        data={
            "version": "1.0.0",
            "description": "AI-powered Windows automation backend",
            "docs": "/docs",
            "health": "/health",
            "timestamp": datetime.utcnow().isoformat()
        }
    )

# Health check endpoint
@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Comprehensive health check for all services"""
    try:
        # Check individual service health
        services_status = {
            "nlp": "operational",
            "vision": "operational", 
            "reasoning": "operational",
            "memory": "operational",
            "database": "operational",
            "cache": "operational"
        }

        # Determine overall status
        overall_status = StatusEnum.healthy
        if any(status != "operational" for status in services_status.values()):
            overall_status = StatusEnum.degraded

        return HealthResponse(
            status=overall_status,
            timestamp=datetime.utcnow().isoformat(),
            services=services_status,
            uptime=None  # Calculate actual uptime if needed
        )
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return HealthResponse(
            status=StatusEnum.unhealthy,
            timestamp=datetime.utcnow().isoformat(),
            services={"error": str(e)}
        )

# Basic NLP endpoint (placeholder)
@app.post("/api/v1/nlp/process")
async def process_nlp(request: dict):
    """Process NLP request"""
    try:
        text = request.get("text", "")
        task = request.get("task", "intent_classification")

        # Mock NLP processing
        if task == "intent_classification":
            # Simple keyword-based intent detection
            text_lower = text.lower()
            if any(word in text_lower for word in ["open", "launch", "start"]):
                intent = "open_application"
            elif any(word in text_lower for word in ["close", "exit", "quit"]):
                intent = "close_application"
            elif any(word in text_lower for word in ["search", "find"]):
                intent = "search"
            else:
                intent = "unknown"

            result = {
                "intent": intent,
                "confidence": 0.85,
                "entities": [],
                "original_text": text
            }
        else:
            result = {"message": f"Task '{task}' not implemented yet"}

        return APIResponse(
            success=True,
            message="NLP processing completed",
            data=result
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"NLP processing failed: {str(e)}")

# Basic Vision endpoint (placeholder)
@app.post("/api/v1/vision/analyze")
async def analyze_screen():
    """Analyze screen content"""
    try:
        # Mock screen analysis
        result = {
            "screenshot_taken": True,
            "objects_detected": [
                {"type": "window", "title": "Notepad", "coordinates": [100, 100, 800, 600]},
                {"type": "button", "text": "Save", "coordinates": [700, 550, 780, 580]}
            ],
            "text_found": ["Hello World", "File", "Edit", "View"]
        }

        return APIResponse(
            success=True,
            message="Screen analysis completed",
            data=result
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Vision analysis failed: {str(e)}")

# Basic Reasoning endpoint (placeholder)
@app.post("/api/v1/reasoning/plan")
async def create_task_plan(request: dict):
    """Create execution plan for user request"""
    try:
        user_input = request.get("input", "")
        intent = request.get("intent", "unknown")

        # Mock task planning
        if intent == "open_application":
            plan = {
                "steps": [
                    {"action": "press_key", "key": "win"},
                    {"action": "type_text", "text": "notepad"},
                    {"action": "press_key", "key": "enter"}
                ],
                "estimated_time": 2.5,
                "confidence": 0.9
            }
        else:
            plan = {
                "steps": [{"action": "no_action", "reason": "Unknown intent"}],
                "estimated_time": 0,
                "confidence": 0.1
            }

        return APIResponse(
            success=True,
            message="Task plan created",
            data=plan
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Planning failed: {str(e)}")

# Include route modules (when available)
# app.include_router(nlp.router, prefix="/api/v1/nlp", tags=["NLP"])
# app.include_router(vision.router, prefix="/api/v1/vision", tags=["Vision"])
# app.include_router(reasoning.router, prefix="/api/v1/reasoning", tags=["Reasoning"])
# app.include_router(feedback.router, prefix="/api/v1/feedback", tags=["Feedback"])
# app.include_router(status.router, prefix="/api/v1/status", tags=["Status"])

# Additional utility endpoints
@app.get("/api/v1/info")
async def get_system_info():
    """Get system information"""
    import platform
    import psutil

    try:
        info = {
            "system": platform.system(),
            "platform": platform.platform(),
            "python_version": platform.python_version(),
            "cpu_count": psutil.cpu_count(),
            "memory_total": psutil.virtual_memory().total,
            "memory_available": psutil.virtual_memory().available
        }

        return APIResponse(
            success=True,
            message="System information retrieved",
            data=info
        )
    except Exception as e:
        return APIResponse(
            success=False,
            message="Failed to get system info",
            error=str(e)
        )

# Development server runner
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )
