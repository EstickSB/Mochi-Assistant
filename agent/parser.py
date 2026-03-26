import json
import re

def parse_llm_response(text: str):
    """
    Tries to extract and parse a JSON array from the LLM's text response.
    """
    # 1. Try to find JSON array brackets [ ]
    match = re.search(r'\[.*\]', text, re.DOTALL)
    if match:
        json_str = match.group(0)
    else:
        # 2. Maybe it's a single object { }
        match_obj = re.search(r'\{.*\}', text, re.DOTALL)
        if match_obj:
            json_str = "[" + match_obj.group(0) + "]"
        else:
            raise ValueError("No JSON format detected in the response.")
            
    try:
        data = json.loads(json_str)
        if isinstance(data, dict):
             return [data]
        return data
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to decode JSON: {e}")
