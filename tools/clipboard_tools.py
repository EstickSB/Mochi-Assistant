import pyperclip

def read_clipboard() -> str:
    """Reads text from the clipboard"""
    try:
        content = pyperclip.paste()
        return content if content else "[Clipboard is empty]"
    except Exception as e:
        return f"Failed to read clipboard: {e}"

def write_clipboard(text: str) -> str:
    """Writes text to the clipboard"""
    try:
        pyperclip.copy(text)
        return "Successfully copied to clipboard."
    except Exception as e:
        return f"Failed to write to clipboard: {e}"
