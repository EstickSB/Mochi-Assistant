import threading

_state_lock = threading.Lock()
_current_state = "idle"

def set_state(state: str):
    global _current_state
    with _state_lock:
        _current_state = state

def get_state() -> str:
    with _state_lock:
        return _current_state
