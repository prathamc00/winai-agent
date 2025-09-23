import re
from typing import List, Dict
from api.schemas.nlp_schemas import Entity

class EntityExtractor:
    def __init__(self):
        # Define patterns for common Windows automation entities
        self.patterns = {
            "APPLICATION": [
                r'\b(notepad|calculator|chrome|firefox|word|excel|powerpoint|outlook)\b',
                r'\b(\w+\.exe)\b'
            ],
            "FILE_PATH": [
                r'[A-Za-z]:\\(?:[^\\/:*?"<>|\r\n]+\\)*[^\\/:*?"<>|\r\n]*',
                r'\\\\[^\\/:*?"<>|\r\n]+\\[^\\/:*?"<>|\r\n]*'
            ],
            "WINDOW_TITLE": [
                r'"([^"]+)"',
                r"'([^']+)'"
            ],
            "COORDINATES": [
                r'\b(\d+),\s*(\d+)\b',
                r'\bx:\s*(\d+),?\s*y:\s*(\d+)\b'
            ],
            "KEYBOARD_KEY": [
                r'\b(ctrl|alt|shift|enter|escape|tab|space|delete|backspace)\b',
                r'\b(f\d+)\b'
            ],
            "TIME_DURATION": [
                r'\b(\d+)\s*(seconds?|minutes?|hours?)\b',
                r'\b(\d+)\s*(sec|min|hr)s?\b'
            ]
        }
    
    def extract_entities(self, text: str) -> List[Entity]:
        """Extract entities from text using pattern matching"""
        entities = []
        text_lower = text.lower()
        
        for entity_type, patterns in self.patterns.items():
            for pattern in patterns:
                matches = re.finditer(pattern, text_lower, re.IGNORECASE)
                for match in matches:
                    entity = Entity(
                        text=match.group(),
                        label=entity_type,
                        start=match.start(),
                        end=match.end(),
                        confidence=0.8  # Static confidence for pattern matching
                    )
                    entities.append(entity)
        
        # Remove overlapping entities (keep longer ones)
        entities = self._remove_overlaps(entities)
        return entities
    
    def _remove_overlaps(self, entities: List[Entity]) -> List[Entity]:
        """Remove overlapping entities, keeping the longer ones"""
        if not entities:
            return entities
        
        # Sort by start position
        entities.sort(key=lambda x: x.start)
        
        filtered = [entities[0]]
        for entity in entities[1:]:
            last_entity = filtered[-1]
            # Check for overlap
            if entity.start < last_entity.end:
                # Keep the longer entity
                if (entity.end - entity.start) > (last_entity.end - last_entity.start):
                    filtered[-1] = entity
            else:
                filtered.append(entity)
        
        return filtered