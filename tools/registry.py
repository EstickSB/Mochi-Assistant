import json
from .os_tools import open_app, open_url
from .clipboard_tools import read_clipboard, write_clipboard
from .text_tools import correct_text, respond, type_text
from .reminder_tools import create_reminder, get_all_reminders, get_reminders_by_date, get_reminders_by_range, search_reminders
from .memory_tools import save_memory, get_memory
from .file_system_tools import open_folder, list_directory, open_file, find_on_desktop, open_project, get_desktop_path

# Map string action names to actual python functions
TOOLS_MAP = {
    "open_app": open_app,
    "open_url": open_url,
    "type_text": type_text,
    "read_clipboard": read_clipboard,
    "write_clipboard": write_clipboard,
    "correct_text": correct_text,
    "respond": respond,
    "create_reminder": create_reminder,
    "get_all_reminders": get_all_reminders,
    "get_reminders_by_date": get_reminders_by_date,
    "get_reminders_by_range": get_reminders_by_range,
    "search_reminders": search_reminders,
    "save_memory": save_memory,
    "get_memory": get_memory,
    "open_folder": open_folder,
    "list_directory": list_directory,
    "open_file": open_file,
    "find_on_desktop": find_on_desktop,
    "open_project": open_project,
    "get_desktop_path": get_desktop_path
}

# The schema definition sent to the LLM to know what it can do
TOOLS_SCHEMA = [
    {
        "name": "respond",
        "description": "Say something to the user. Use this to respond to questions or confirm actions.",
        "parameters": {
            "message": "The message to speak to the user"
        }
    },
    {
        "name": "open_app",
        "description": "Opens an application on the user's computer (e.g. notepad, calc).",
        "parameters": {
            "app_name": "The name of the application or executable to open"
        }
    },
    {
        "name": "open_url",
        "description": "Opens a given URL in the default web browser.",
        "parameters": {
            "url": "El enlace a abrir (e.g., https://facebook.com)"
        }
    },
    {
        "name": "type_text",
        "description": "Escribe texto de manera simulada en pantalla o lo copia al portapapeles.",
        "parameters": {
            "text": "El texto que deseas escribir"
        }
    },
    {
        "name": "read_clipboard",
        "description": "Reads the current text content of the user's system clipboard.",
        "parameters": {}
    },
    {
        "name": "write_clipboard",
        "description": "Writes text to the user's system clipboard.",
        "parameters": {
            "text": "The text to copy to the clipboard"
        }
    },
    {
        "name": "correct_text",
        "description": "Receives corrected text and copies it to the user's clipboard.",
        "parameters": {
            "text": "The grammatically corrected text"
        }
    },
    {
        "name": "create_reminder",
        "description": "Sets a reminder for the user.",
        "parameters": {
            "time": "When the reminder should trigger (e.g., 'tomorrow 5pm', 'in 10 mins')",
            "text": "The task to remind the user about"
        }
    },
    {
        "name": "save_memory",
        "description": "Guarda información importante sobre el usuario o el contexto a largo plazo.",
        "parameters": {
            "key": "Clave para identificar la información",
            "value": "El valor o detalle a guardar"
        }
    },
    {
        "name": "get_memory",
        "description": "Recupera información de la memoria usando una clave específica, o toda si no tiene clave.",
        "parameters": {
            "key": "Clave para buscar (opcional)"
        }
    },
    {
        "name": "open_folder",
        "description": "Abre una carpeta o directorio físico en el explorador de archivos del sistema.",
        "parameters": {
            "path": "La ruta absoluta de la carpeta a abrir"
        }
    },
    {
        "name": "list_directory",
        "description": "Muestra los archivos y carpetas que hay dentro de una ruta o directorio.",
        "parameters": {
            "path": "La ruta absoluta del directorio a inspeccionar"
        }
    },
    {
        "name": "open_file",
        "description": "Abre un archivo individual con su aplicación por defecto del sistema.",
        "parameters": {
            "path": "La ruta absoluta del archivo a abrir"
        }
    },
    {
        "name": "find_on_desktop",
        "description": "Busca archivos o carpetas por nombre (o fragmento) en el Escritorio del usuario y devuelve su ruta real.",
        "parameters": {
            "name": "Nombre o palabra clave a buscar en el Escritorio"
        }
    },
    {
        "name": "open_project",
        "description": "Abre una carpeta de proyecto utilizando una aplicación específica (ej., un IDE como vscode o antigravity).",
        "parameters": {
            "path": "La ruta absoluta del directorio del proyecto",
            "app_name": "Nombre de la aplicación para ejecutarlo (ej. code, antigravity)"
        }
    },
    {
        "name": "get_desktop_path",
        "description": "Obtiene la ruta absoluta (folder path) del Escritorio del sistema.",
        "parameters": {}
    },
    {
        "name": "get_all_reminders",
        "description": "Obtiene todos los recordatorios, agenda o eventos guardados en la memoria.",
        "parameters": {}
    },
    {
        "name": "get_reminders_by_date",
        "description": "Busca eventos o recordatorios para una fecha exacta.",
        "parameters": {
            "date": "La fecha a buscar estrictamente en formato AAAA-MM-DD"
        }
    },
    {
        "name": "get_reminders_by_range",
        "description": "Filtra recordatorios que caigan dentro de un periodo (e.g., 'este año', 'esta semana').",
        "parameters": {
            "start_date": "La fecha de inicio estrictamente en formato AAAA-MM-DD",
            "end_date": "La fecha límite estrictamente en formato AAAA-MM-DD"
        }
    },
    {
        "name": "search_reminders",
        "description": "Busca recordatorios por palabra clave de tema u objetivo (e.g. 'citas', 'santiago').",
        "parameters": {
            "keyword": "Término a buscar para filtrar los recordatorios"
        }
    }
]

def get_tools_schema_json():
    return json.dumps(TOOLS_SCHEMA, indent=2)

def execute_tool(action_name: str, params: dict) -> str:
    if action_name not in TOOLS_MAP:
        return f"Error: Tool '{action_name}' does not exist."
    
    func = TOOLS_MAP[action_name]
    try:
        result = func(**params)
        return str(result)
    except Exception as e:
        return f"Error executing '{action_name}': {e}"
