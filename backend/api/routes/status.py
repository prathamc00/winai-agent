from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    """General health check endpoint"""
    return {
        "status": "healthy",
        "service": "windows-ai-agent",
        "version": "1.0.0"
    }

@router.get("/")
async def status():
    """Get system status"""
    return {
        "api_status": "running",
        "services": {
            "nlp": "active",
            "vision": "active", 
            "reasoning": "active",
            "feedback": "active"
        }
    }