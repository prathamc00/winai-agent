from typing import Dict, List
from api.schemas.nlp_schemas import Intent

class IntentClassifier:
    def __init__(self):
        # Define intent patterns for Windows automation tasks
        self.intent_patterns = {
            "OPEN_APPLICATION": [
                "open", "launch", "start", "run", "execute"
            ],
            "CLOSE_APPLICATION": [
                "close", "quit", "exit", "terminate", "kill"
            ],
            "CLICK_ELEMENT": [
                "click", "press", "tap", "select"
            ],
            "TYPE_TEXT": [
                "type", "write", "enter", "input", "fill"
            ],
            "NAVIGATE": [
                "go to", "navigate", "browse", "visit", "open url"
            ],
            "WAIT": [
                "wait", "pause", "delay", "sleep"
            ],
            "SCREENSHOT": [
                "screenshot", "capture", "take picture", "screen grab"
            ],
            "SCROLL": [
                "scroll", "scroll down", "scroll up", "page down", "page up"
            ],
            "KEYBOARD_SHORTCUT": [
                "ctrl", "alt", "shift", "hotkey", "shortcut"
            ],
            "FILE_OPERATION": [
                "save", "copy", "move", "delete", "rename", "create file"
            ]
        }
    
    def classify_intent(self, text: str) -> Intent:
        """Classify the intent of the input text"""
        text_lower = text.lower()
        
        # Score each intent based on keyword matches
        intent_scores = {}
        
        for intent_name, keywords in self.intent_patterns.items():
            score = 0
            for keyword in keywords:
                if keyword in text_lower:
                    # Give higher score for exact matches
                    if keyword == text_lower.strip():
                        score += 2.0
                    else:
                        score += 1.0
            
            if score > 0:
                intent_scores[intent_name] = score / len(keywords)
        
        if not intent_scores:
            return Intent(intent="UNKNOWN", confidence=0.0)
        
        # Get the highest scoring intent
        best_intent = max(intent_scores.items(), key=lambda x: x[1])
        
        return Intent(
            intent=best_intent[0],
            confidence=min(best_intent[1], 1.0)  # Cap confidence at 1.0
        )