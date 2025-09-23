from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def vision_health():
    """Health check for vision service"""
    return {"status": "healthy", "service": "vision"}

@router.post("/analyze")
async def analyze_screen():
    """Placeholder for screen analysis endpoint"""
    return {"message": "Vision analysis endpoint - to be implemented"}