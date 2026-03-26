import sys
from agent.executor import AgentExecutor

def print_banner():
    banner = """
    ======================================
    [ MochiDesk ] - Local AI Assistant
    ======================================
    Type 'quit' or 'exit' to stop.
    """
    print(banner)

def main():
    print_banner()
    
    agent = AgentExecutor()
    print("[MochiDesk System]: Assistant initialized. I am ready to help!")
    
    while True:
        try:
            user_input = input("\\n[You]: ")
            if user_input.lower() in ['quit', 'exit']:
                print("\\n[MochiDesk]: Goodbye!")
                sys.exit(0)
            
            if not user_input.strip():
                continue
                
            agent.process_input(user_input)
            
        except KeyboardInterrupt:
            print("\\n[MochiDesk]: Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"\\n[System Error]: {e}")

if __name__ == "__main__":
    main()
