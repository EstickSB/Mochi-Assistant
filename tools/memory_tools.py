import json
import os

MEMORY_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "persistent_memory.json")

def _load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def _save_memory_data(data):
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Error saving memory: {e}")

def save_memory(key: str, value: str):
    """Guarda un valor en la memoria persistente."""
    data = _load_memory()
    if not isinstance(data, dict):
        data = {}
    data[key] = value
    _save_memory_data(data)
    return f"Memoria guardada: {key} = {value}"

def get_memory(key: str = ""):
    """Obtiene un valor de la memoria persistente, o toda la memoria si no se especifica clave."""
    data = _load_memory()
    if key:
        return data.get(key, f"No hay información guardada para la clave: {key}")
    
    if not data:
        return "La memoria est\u00e1 vac\u00eda."
    return "Memorias actuales: " + json.dumps(data, ensure_ascii=False)
