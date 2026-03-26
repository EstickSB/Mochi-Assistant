from datetime import datetime, timedelta
from .intent_classifier import classify_intent
from .date_parser import parse_month_to_range, get_year_range

def route_request(user_input: str):
    """
    Acts as a Smart Router.
    If the intent classifier reliably recognizes a command, it returns the tool 
    invocation JSON actions directly, bypassing the LLM.
    If ambiguous, returns None.
    """
    classified = classify_intent(user_input)
    intent = classified["intent"]
    params = classified["params"]
    
    if intent == "general_query":
        return None
        
    actions = []
    
    if intent == "get_reminders_by_month":
        start_dt, end_dt = parse_month_to_range(params["month_str"])
        if start_dt and end_dt:
            actions.append({
                "action": "get_reminders_by_range",
                "params": {"start_date": start_dt, "end_date": end_dt}
            })
        else:
            return None # fallback to LLM if month parsing fails
            
    elif intent == "get_reminders_by_year":
        start_dt, end_dt = get_year_range()
        actions.append({
            "action": "get_reminders_by_range",
            "params": {"start_date": start_dt, "end_date": end_dt}
        })
        
    elif intent == "get_reminders_by_date":
        target_date = datetime.now() + timedelta(days=params.get("day_offset", 0))
        date_str = target_date.strftime("%Y-%m-%d")
        actions.append({
            "action": "get_reminders_by_date",
            "params": {"date": date_str}
        })

    elif intent == "get_all_reminders":
        actions.append({
            "action": "get_all_reminders",
            "params": {}
        })
        
    elif intent == "open_app":
        actions.append({
            "action": "open_app",
            "params": {"app_name": params["app"]}
        })
        
    elif intent == "open_project":
        actions.append({
            "action": "open_project",
            "params": {
                "path": params["path"],
                "app_name": params["app_name"]
            }
        })
        
    if actions:
        return actions
    
    return None
