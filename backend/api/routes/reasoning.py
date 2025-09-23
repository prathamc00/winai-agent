from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def reasoning_health():
    """Health check for reasoning service"""
    return {"status": "healthy", "service": "reasoning"}

@router.post("/plan")
async def create_plan():
    """Placeholder for task planning endpoint"""
    return {"message": "Reasoning planning endpoint - to be implemented"}