import re
from typing import Dict, Any, Optional

def parse_command(text: Optional[str]) -> Dict[str, Any]:
    """
    Parses a transcribed command string into an intent and target.
    Currently only supports the 'OPEN' intent and handles various edge cases.
    """
    if not text:
        return {"intent": "EMPTY_COMMAND", "target": None}
    
    # Normalize text: strip leading/trailing spaces and collapse multiple spaces inside
    normalized_text = re.sub(r'\s+', ' ', text).strip()
    
    if not normalized_text:
        return {"intent": "EMPTY_COMMAND", "target": None}
        
    # Split the string by the first space to isolate the first word
    parts = normalized_text.split(' ', 1)
    first_word = parts[0]
    
    # Case 2: Intent matching is case-insensitive
    if first_word.lower() == "open":
        intent = "OPEN"
        # If there's a target
        if len(parts) > 1 and parts[1].strip():
            target = parts[1].strip()
            return {"intent": intent, "target": target}
        else:
            # Case 3: Missing Target
            return {"intent": intent, "target": None, "status": "INVALID"}
    else:
        # Case 6 & 7: Unknown Intent and No Intent
        return {"intent": "UNKNOWN", "target": None}
