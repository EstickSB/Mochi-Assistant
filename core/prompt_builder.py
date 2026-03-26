import os
import platform
from datetime import datetime
from tools.registry import get_tools_schema_json
from tools.memory_tools import get_memory

BRAIN_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "brain")

def build_system_prompt() -> str:
    """
    Reads all .md files from the brain/ directory, combines them,
    and dynamically injects the necessary runtime context.
    """
    if not os.path.exists(BRAIN_DIR):
        print(f"[Warning] Brain directory not found at {BRAIN_DIR}. Falling back to empty system prompt.")
        return ""
        
    prompt_parts = []
    
    # We sort to ensure deterministic injection (ALMA.md first, then CONTEXTO, MEMORIA, etc.)
    files = sorted([f for f in os.listdir(BRAIN_DIR) if f.endswith(".md")])
    
    for filename in files:
        filepath = os.path.join(BRAIN_DIR, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            prompt_parts.append(content)
            
    # Combine all parts
    full_prompt = "\n\n".join(prompt_parts)
    
    # Safe import logic for system stats
    try:
        import psutil
        cpu_u = str(psutil.cpu_percent(interval=None))
        ram_u = str(round(psutil.virtual_memory().available / (1024.0 ** 3), 2)) + " GB"
    except ImportError:
        cpu_u = "Desconocido (requiere psutil)"
        ram_u = "Desconocido (requiere psutil)"
        
    try:
        system_user = os.getlogin()
    except Exception:
        system_user = "Usuario local"

    # Dynamic runtime variables mapping to user's new CONTEXTO.md
    dynamic_vars = {
        "{os_name}": platform.system(),
        "{os_version}": platform.release(),
        "{system_user}": system_user,
        "{current_working_directory}": os.getcwd(),
        "{current_time}": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "{timezone}": str(datetime.now().astimezone().tzinfo),
        "{cpu_usage}": cpu_u,
        "{ram_available}": ram_u,
        "{active_processes}": "N/A",
        "{interface_mode}": "CLI",
        "{internet_status}": "Conectado",
        "{open_apps}": "No disponible",
        "{last_action}": "Ninguna",
        "{recent_paths}": "Ninguna",
        "{tools_json}": get_tools_schema_json(),
        "{dynamic_memory}": get_memory() # Returns either the JSON memory or an empty state string
    }
    
    # Safe replacement without str.format to avoid crashing on random `{` from JSON examples in the prompt
    for key, value in dynamic_vars.items():
        if value is None: value = "N/A"
        full_prompt = full_prompt.replace(key, str(value))
        
    return full_prompt
