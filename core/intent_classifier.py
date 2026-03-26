import re

def classify_intent(text: str) -> dict:
    """
    Classifies intent strictly via keywords/regex to bypass LLM.
    Returns {"intent": "...", "params": {...}} or {"intent": "general_query", "params": {}}
    """
    text_lower = text.lower().strip()
    
    # Extracción simple de mes
    # "qué citas tengo en abril"
    meses_pat = r'\b(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\b'
    if ("citas" in text_lower or "recordatorios" in text_lower or "agenda" in text_lower or "eventos" in text_lower):
        
        # Test for specific month
        mes_match = re.search(meses_pat, text_lower)
        if mes_match:
            return {"intent": "get_reminders_by_month", "params": {"month_str": mes_match.group(1)}}
            
        # Test for year
        if "este año" in text_lower or "el año" in text_lower:
            return {"intent": "get_reminders_by_year", "params": {}}
            
        # Test for exact word triggers (hoy, mañana)
        if "hoy" in text_lower:
            return {"intent": "get_reminders_by_date", "params": {"day_offset": 0}}
        if "mañana" in text_lower:
            return {"intent": "get_reminders_by_date", "params": {"day_offset": 1}}
            
        # Generic query -> all
        if "que tengo" in text_lower or "mis recordatorios" in text_lower:
            return {"intent": "get_all_reminders", "params": {}}

    # Apps
    app_match = re.search(r'^\s*abre\s+(?!el\s+proyecto\b)(?!la\s+carpeta\b)([a-zA-Z0-9_\-\s]+)$', text_lower)
    if app_match:
        app_name = app_match.group(1).strip()
        # prevent confusing generic words as apps if it's too long
        if len(app_name) < 20: 
            return {"intent": "open_app", "params": {"app": app_name}}
            
    # Projects
    # "abre mi proyecto lacarta con antigravity"
    # "abre el proyecto lacarta"
    proj_match = re.search(r'abre\s+(?:el\s+proyecto|mi\s+proyecto)\s+([a-zA-Z0-9_\-]+)(?:\s+con\s+([a-zA-Z0-9_\-]+))?', text_lower)
    if proj_match:
        return {
            "intent": "open_project", 
            "params": {
                "path": proj_match.group(1).strip(),
                "app_name": proj_match.group(2).strip() if proj_match.group(2) else "code"
            }
        }
        
    return {"intent": "general_query", "params": {}}
