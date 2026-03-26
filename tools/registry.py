import json
from .os_tools import open_application
from .clipboard_tools import read_clipboard, write_clipboard
from .text_tools import correct_text, speak
from .reminder_tools import set_reminder

# Map string action names to actual python functions
TOOLS_MAP = {
    "open_application": open_application,
    "read_clipboard": read_clipboard,
    "write_clipboard": write_clipboard,
    "correct_text": correct_text,
    "speak": speak,
    "set_reminder": set_reminder
}

# The schema definition sent to the LLM to know what it can do
TOOLS_SCHEMA = [
    {
        "name": "speak",
        "description": "Say something to the user. Use this to respond to questions or confirm actions.",
        "parameters": {
            "text": "The message to speak to the user"
        }
    },
    {
        "name": "open_application",
        "description": "Opens an application on the user's computer (e.g. notepad, calc).",
        "parameters": {
            "app_name": "The name of the application or executable to open"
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
        "name": "set_reminder",
        "description": "Sets a reminder for the user.",
        "parameters": {
            "time_str": "When the reminder should trigger (e.g., 'tomorrow 5pm', 'in 10 mins')",
            "task": "The task to remind the user about"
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
