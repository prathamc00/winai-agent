from fastapi import APIRouter, HTTPException
from api.schemas.nlp_schemas import ParseRequest, ParseResponse
from nlp.preprocessing import TextPreprocessor
from nlp.entity_extractor import EntityExtractor
from nlp.intent_classifier import IntentClassifier

router = APIRouter()

# Initialize NLP components
preprocessor = TextPreprocessor()
entity_extractor = EntityExtractor()
intent_classifier = IntentClassifier()

@router.post("/parse", response_model=ParseResponse)
async def parse_text(request: ParseRequest):
    """
    Parse natural language text for Windows automation tasks.
    
    This endpoint processes user input to extract:
    - Intent (what action to perform)
    - Entities (applications, files, coordinates, etc.)
    - Preprocessed tokens
    """
    try:
        # Preprocess the text
        preprocessed = preprocessor.preprocess(request.text)
        
        # Extract entities if requested
        entities = []
        if request.include_entities:
            entities = entity_extractor.extract_entities(request.text)
        
        # Classify intent if requested
        intent = None
        if request.include_intent:
            intent = intent_classifier.classify_intent(request.text)
        
        return ParseResponse(
            original_text=request.text,
            processed_text=preprocessed["cleaned"],
            entities=entities,
            intent=intent,
            tokens=preprocessed["tokens"],
            success=True
        )
    
    except Exception as e:
        return ParseResponse(
            original_text=request.text,
            processed_text="",
            entities=[],
            intent=None,
            tokens=[],
            success=False,
            error_message=str(e)
        )

@router.get("/health")
async def nlp_health():
    """Health check for NLP service"""
    return {"status": "healthy", "service": "nlp"}

@router.get("/intents")
async def get_supported_intents():
    """Get list of supported intents"""
    return {
        "supported_intents": list(intent_classifier.intent_patterns.keys()),
        "total_count": len(intent_classifier.intent_patterns)
    }

@router.get("/entities")
async def get_supported_entities():
    """Get list of supported entity types"""
    return {
        "supported_entities": list(entity_extractor.patterns.keys()),
        "total_count": len(entity_extractor.patterns)
    }