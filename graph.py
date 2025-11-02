from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Optional
from nodes import UserInputNode, AgentA, AgentB, MemoryNode, JudgeNode

class DebateState(TypedDict):
    topic: str
    current_round: int
    arguments: List[str]  # List of arguments in order
    memory: str  # Structured summary
    winner: Optional[str]
    log: List[str]  # For logging all messages

def create_graph():
    graph = StateGraph(DebateState)

    # Add nodes
    graph.add_node("user_input", UserInputNode())
    graph.add_node("agent_a", AgentA())
    graph.add_node("agent_b", AgentB())
    graph.add_node("memory", MemoryNode())
    graph.add_node("judge", JudgeNode())

    # Define edges
    graph.set_entry_point("user_input")

    # After user input, start with Agent A for round 1
    graph.add_edge("user_input", "agent_a")

    # Alternating agents with memory update after each
    graph.add_edge("agent_a", "memory")
    graph.add_edge("agent_b", "memory")

    # After memory, check if round < 8, if yes, next agent, else judge
    def route_after_memory(state):
        if state["current_round"] <= 8:
            if state["current_round"] % 2 == 0:  # After even round (Agent B spoke), next is Agent A
                return "agent_a"
            else:
                return "agent_b"
        else:
            return "judge"

    graph.add_conditional_edges("memory", route_after_memory)
            
    graph.add_edge("judge", END)

    return graph.compile()
