import subprocess
import webbrowser

def open_app(app_name: str) -> str:
    """Opens a Windows application"""
    try:
        subprocess.Popen(f"start {app_name}", shell=True)
        return f"Successfully opened {app_name}."
    except Exception as e:
        return f"Failed to open {app_name}: {e}"

def open_url(url: str) -> str:
    """Abre un link web en el navegador por defecto."""
    try:
        webbrowser.open(url)
        return f"Opened {url} in the browser."
    except Exception as e:
        return f"Failed to open URL: {e}"
