from typing import Dict, Any

class UserInputNode:
    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        # In CLI, this will be handled in main.py, but for graph, assume topic is set
        # For now, placeholder
        return state

class AgentA:
    def __init__(self, persona="Scientist"):
        self.persona = persona

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
    
        argument = f"As a {self.persona}, I argue that AI should be regulated due to potential risks."
        state["arguments"].append(f"[Round {state['current_round']}] {self.persona}: {argument}")
        state["log"].append(f"AgentA: {argument}")
        state["current_round"] += 1
        return state
class AgentB:
    def __init__(self, persona="Philosopher"):
        self.persona = persona

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        # Mock response for demo
        argument = f"As a {self.persona}, I argue that regulation could stifle innovation."
        state["arguments"].append(f"[Round {state['current_round']}] {self.persona}: {argument}")
        state["log"].append(f"AgentB: {argument}")
        state["current_round"] += 1
        return state
    
class MemoryNode:
    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        # Mock summary
        if state["arguments"]:
            last_arg = state["arguments"][-1]
            state["memory"] = f"Summary: {last_arg[:50]}..."
            state["log"].append(f"Memory updated: {state['memory']}")
        return state

class JudgeNode:
    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        # Mock judgment
        judgment = "Summary of debate: Both sides presented strong arguments. Winner: Scientist Reason: More grounded in safety."
        state["log"].append(f"Judge: {judgment}")
        state["winner"] = "Scientist"
        return state
