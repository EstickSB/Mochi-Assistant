import json
import os
from datetime import datetime

REMINDERS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reminders.json")

def _load_reminders():
    if not os.path.exists(REMINDERS_FILE):
        return []
    try:
        with open(REMINDERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def _save_reminders(data):
    try:
        with open(REMINDERS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Error saving reminders: {e}")

def create_reminder(text: str, time: str) -> str:
    """
    Creates a new reminder. 
    'time' should preferably be 'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM'.
    """
    reminders = _load_reminders()
    new_reminder = {
        "text": text,
        "time": time,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    reminders.append(new_reminder)
    _save_reminders(reminders)
    print(f"\n[*] Reminder recorded: '{text}' at {time}")
    return f"Reminder successfully saved for {time}: {text}"

def get_all_reminders() -> str:
    """Returns all stored reminders."""
    reminders = _load_reminders()
    if not reminders:
        return "No hay recordatorios guardados."
    return json.dumps(reminders, ensure_ascii=False)

def get_reminders_by_date(date: str) -> str:
    """Returns reminders that match a specific date (e.g., 'YYYY-MM-DD')."""
    reminders = _load_reminders()
    results = [r for r in reminders if r.get("time", "").startswith(date)]
    if not results:
        return f"No hay recordatorios para la fecha {date}."
    return json.dumps(results, ensure_ascii=False)

def get_reminders_by_range(start_date: str, end_date: str) -> str:
    """Returns reminders that fall between start_date and end_date (inclusive). Dates should be 'YYYY-MM-DD'."""
    reminders = _load_reminders()
    results = []
    for r in reminders:
        val = str(r.get("time", ""))
        r_time = val[0:10] if len(val) >= 10 else val
        if r_time and start_date <= r_time <= end_date:
            results.append(r)
    
    if not results:
        return f"No hay recordatorios entre {start_date} y {end_date}."
    return json.dumps(results, ensure_ascii=False)

def search_reminders(keyword: str) -> str:
    """Returns reminders that contain the keyword in their text."""
    reminders = _load_reminders()
    keyword_lower = keyword.lower()
    results = [r for r in reminders if keyword_lower in r.get("text", "").lower()]
    
    if not results:
        return f"No se encontraron recordatorios con la palabra clave '{keyword}'."
    return json.dumps(results, ensure_ascii=False)
