import os
import subprocess
from pathlib import Path

def get_desktop_path() -> str:
    """Returns the absolute path of the user's Desktop"""
    return str(Path.home() / "Desktop")

def find_on_desktop(name: str) -> str:
    """
    Searches for a file or folder inside the user's Desktop.
    Returns the full path if found, or an error message.
    """
    desktop = Path(get_desktop_path())
    if not desktop.exists():
        return f"Error: Desktop folder not found at {desktop}"
    
    # Simple case-insensitive search
    name_lower = name.lower()
    for item in desktop.rglob("*"):
        if name_lower in item.name.lower():
            return str(item.resolve())
            
    return f"Error: '{name}' no fue encontrado en el escritorio."

def open_folder(path: str) -> str:
    """Opens a folder in the system file explorer"""
    folder = Path(path)
    if not folder.exists() or path == "...":
        # Smart fallback: Try finding it on desktop if the raw name was given
        fallback_path = find_on_desktop(folder.name if path != "..." else "unknown")
        if "Error" not in fallback_path:
            folder = Path(fallback_path)
        else:
            return f"Error: The directory '{path}' does not exist and could not be found via desktop search."
            
    if not folder.is_dir():
        return f"Error: The path '{folder}' is not a directory."
        
    try:
        os.startfile(folder)
        return f"Abriendo carpeta: {folder}"
    except Exception as e:
        return f"Error abriendo carpeta: {e}"

def list_directory(path: str) -> str:
    """Returns a list of files and folders inside a directory"""
    target = Path(path)
    if not target.exists():
        return f"Error: The path '{path}' does not exist."
    if not target.is_dir():
        return f"Error: The path '{path}' is not a directory."
        
    try:
        items = list(target.iterdir())
        files = [f.name for f in items if f.is_file()]
        dirs = [d.name for d in items if d.is_dir()]
        return f"Directorios: {dirs}\nArchivos: {files}"
    except Exception as e:
        return f"Error leyendo directorio: {e}"

def open_file(path: str) -> str:
    """Opens a file with the default system application"""
    file_path = Path(path)
    if not file_path.exists():
        return f"Error: The file '{path}' does not exist."
    if not file_path.is_file():
        return f"Error: The path '{path}' is not a file."
        
    try:
        os.startfile(file_path)
        return f"Abriendo archivo: {path}"
    except Exception as e:
        return f"Error abriendo archivo: {e}"

def open_project(path: str, app_name: str) -> str:
    """Opens a project folder using a specific application (e.g. VS Code, Antigravity)"""
    project_path = Path(path)
    if not project_path.exists() or path == "...":
        # Smart fallback: try to find the project folder on desktop
        fallback_path = find_on_desktop(project_path.name if path != "..." else "unknown")
        if "Error" not in fallback_path:
            project_path = Path(fallback_path)
        else:
            return f"Error: The project path '{path}' does not exist and could not be found via desktop search."
            
    try:
        subprocess.Popen(f"start {app_name} \"{project_path}\"", shell=True)
        return f"Abriendo proyecto '{project_path.name}' con {app_name}."
    except Exception as e:
        return f"Error abriendo proyecto con {app_name}: {e}"
