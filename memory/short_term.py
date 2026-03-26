class Memory:
    def __init__(self):
        self.history = []

    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})

    def get_messages(self):
        return self.history
        
    def clear(self):
        self.history = []
