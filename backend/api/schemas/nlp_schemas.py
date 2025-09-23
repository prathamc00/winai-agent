from pydantic import BaseModel
from typing import List, Dict, Optional

class ParseRequest(BaseModel):
    text: str
    include_entities: bool = True
    include_intent: bool = True

class Entity(BaseModel):
    text: str
    label: str
    start: int
    end: int
    confidence: float

class Intent(BaseModel):
    intent: str
    confidence: float

class ParseResponse(BaseModel):
    original_text: str
    processed_text: str
    entities: List[Entity] = []
    intent: Optional[Intent] = None
    tokens: List[str] = []
    success: bool = True
    error_message: Optional[str] = None