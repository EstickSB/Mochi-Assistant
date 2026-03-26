import sys
import threading
from agent.executor import AgentExecutor
from ui.overlay import start_overlay
from core.state_manager import set_state

def print_banner():
    banner = """
    ======================================
    [ MochiDesk ] - Local AI Assistant
    ======================================
    Type 'quit' or 'exit' to stop.
    """
    print(banner)

def cli_loop():
    print_banner()
    agent = AgentExecutor()
    print("[MochiDesk System]: Assistant initialized. I am ready to help!")
    
    while True:
        try:
            set_state("idle")
            user_input = input("\n[You]: ")
            if user_input.lower() in ['quit', 'exit']:
                print("\n[MochiDesk]: Goodbye!")
                # Force exit via os since sys.exit drops only the child thread
                import os
                os._exit(0)
            
            if not user_input.strip():
                continue
            
            set_state("listening")
            agent.process_input(user_input)
            
        except KeyboardInterrupt:
            print("\n[MochiDesk]: Goodbye!")
            import os
            os._exit(0)
        except Exception as e:
            set_state("error")
            print(f"\n[System Error]: {e}")

def main():
    # Start the CLI interface in a background daemon thread
    cli_thread = threading.Thread(target=cli_loop, daemon=True)
    cli_thread.start()
    
    # Start the PyQt6 floating overlay securely in the main thread
    start_overlay()

if __name__ == "__main__":
    main()
