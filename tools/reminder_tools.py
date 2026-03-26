import time

def set_reminder(time_str: str, task: str) -> str:
    """
    Sets a mock reminder. 
    In a real application, this would parse the time string and run a background thread.
    """
    print(f"\\n[*] Reminder recorded: '{task}' at {time_str}")
    return f"Reminder set for {time_str}: {task}"
