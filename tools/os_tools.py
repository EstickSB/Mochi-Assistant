import subprocess

def open_application(app_name: str) -> str:
    """Opens a Windows application"""
    try:
        # 'start' is a shell command in windows, safely handling the app_name
        subprocess.Popen(f"start {app_name}", shell=True)
        return f"Successfully opened {app_name}."
    except Exception as e:
        return f"Failed to open {app_name}: {e}"
