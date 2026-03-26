from llm.ollama_client import OllamaClient
from agent.parser import parse_llm_response
from tools.registry import execute_tool, get_tools_schema_json
from memory.short_term import Memory
from core.config import SYSTEM_PROMPT

class AgentExecutor:
    def __init__(self):
        self.llm = OllamaClient()
        self.memory = Memory()
        
        # Initialize the system prompt with tool schema
        self.system_prompt = SYSTEM_PROMPT.format(tools_json=get_tools_schema_json())
        self.memory.add_message("system", self.system_prompt)

    def process_input(self, user_text: str):
        self.memory.add_message("user", user_text)
        
        # Get response from LLM
        raw_response = self.llm.chat(self.memory.get_messages())
        
        # Add assistant's raw response to memory
        self.memory.add_message("assistant", raw_response)
        
        try:
            # Parse actions
            actions = parse_llm_response(raw_response)
            
            tool_results = []
            for action_obj in actions:
                action_name = action_obj.get("action")
                params = action_obj.get("params", {})
                
                if action_name:
                    # Execute tool
                    result = execute_tool(action_name, params)
                    
                    # Store tool execution result
                    if action_name != "speak":
                        tool_results.append(f"Tool '{action_name}' executed. Result: {result}")
            
            # If there are background tool results, add them as a system message so the LLM knows what happened
            if tool_results:
                context_msg = "\\n".join(tool_results)
                self.memory.add_message("system", f"Observation from tools:\\n{context_msg}")
                
        except ValueError as e:
            # Handle invalid JSON gracefully
            error_msg = f"System Error: {str(e)}\\nPlease try again and return ONLY valid JSON array."
            self.memory.add_message("system", error_msg)
            print("[MochiDesk System]: Oops, my brain had a hiccup (JSON parse error).")
