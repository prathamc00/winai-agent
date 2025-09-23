import re
from typing import List

class TextPreprocessor:
    def __init__(self):
        self.contractions = {
            "won't": "will not",
            "can't": "cannot",
            "n't": " not",
            "'re": " are",
            "'ve": " have",
            "'ll": " will",
            "'d": " would",
            "'m": " am"
        }
    
    def clean_text(self, text: str) -> str:
        """Basic text cleaning"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text.strip())
        
        # Expand contractions
        for contraction, expansion in self.contractions.items():
            text = text.replace(contraction, expansion)
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """Simple tokenization"""
        # Basic word tokenization
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens
    
    def preprocess(self, text: str) -> dict:
        """Full preprocessing pipeline"""
        cleaned = self.clean_text(text)
        tokens = self.tokenize(cleaned)
        
        return {
            "original": text,
            "cleaned": cleaned,
            "tokens": tokens
        }