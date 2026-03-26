from llm.groq_client import GroqClient
from agent.parser import parse_llm_response
from tools.registry import execute_tool, get_tools_schema_json
from memory.short_term import Memory
from core.prompt_builder import build_system_prompt
from core.state_manager import set_state

from core.router import route_request

class AgentExecutor:
    def __init__(self):
        self.llm = GroqClient()
        self.memory = Memory()
        
        # Initialize memory with a placeholder system prompt
        self.memory.add_message("system", "Placeholder prompt.")

    def process_input(self, user_text: str):
        # Refresh the system prompt dynamically on every request
        self.memory.history[0] = {"role": "system", "content": build_system_prompt()}
        self.memory.add_message("user", user_text)
        
        actions = route_request(user_text)
        
        if not actions:
            import core.config
            if core.config.USE_LLM:
                # LLM Logic (Complex tasks)
                set_state("thinking")
                raw_response = self.llm.chat(self.memory.get_messages())
                
                if "Groq API Error" in raw_response:
                    print("\n[MochiDesk System]: AI API blocked or no tokens. Switching to OFFLINE MODE.")
                    core.config.USE_LLM = False
                    
                self.memory.add_message("assistant", raw_response)
                
                try:
                    actions = parse_llm_response(raw_response)
                except ValueError:
                    print("\n[MochiDesk System]: Format parse failed, retrying once...")
                    raw_response = self.llm.chat(self.memory.get_messages())
                    self.memory.add_message("assistant", raw_response)
                    try:
                        actions = parse_llm_response(raw_response)
                    except ValueError:
                        print("\n[MochiDesk System]: Re-parse failed! Using Intent Fallback Router.")
                        actions = route_request(user_text)
                        if not actions:
                            actions = [{"action": "respond", "params": {"message": "[Fallback] Formato estricto falló dos veces. No pude inferir por comandos fijos."}}]
            else:
                # OFFLINE MODE FALLBACK
                actions = [{"action": "respond", "params": {"message": "[Modo Offline] El cerebro IA está desconectado. Solo puedo ejecutar tareas locales deterministas (abre [app], citas [mes])."}}]
        
        # Execute tools logic unconditionally
        has_tools = any(a.get("action") and a.get("action") != "respond" for a in actions)
        if has_tools:
            set_state("executing")
        elif any(a.get("action") == "respond" for a in actions):
            set_state("responding")

        tool_results = []
        for action_obj in actions:
            action_name = action_obj.get("action")
            params = action_obj.get("params", {})
            
            if action_name:
                result = execute_tool(action_name, params)
                if action_name != "respond":
                    tool_results.append(f"Tool '{action_name}' executed. Result: {result}")
        
        if tool_results:
            context_msg = "\n".join(tool_results)
            self.memory.add_message("system", f"Observation from tools:\n{context_msg}")
