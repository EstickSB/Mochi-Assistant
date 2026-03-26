import json
import re

def parse_llm_response(text: str):
    """
    Tries to extract and parse a JSON array from the LLM's text response using a safe fallback approach.
    """
    try:
        return json.loads(text)
    except:
        print("\n[MochiDesk System]: JSON parse error, attempting recovery...")
        
        # intentar extraer JSON manualmente
        match = re.search(r'\[.*\]', text, re.DOTALL)
        
        if match:
            try:
                return json.loads(match.group())
            except:
                pass
                
        # Fallback de emergencia
        raise ValueError("PARSE_ERROR")
