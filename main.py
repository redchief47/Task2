import os
from graph import create_graph
from utils import setup_logging, log_message

def main():
    logger = setup_logging()

    # Get topic from user
    topic = input("Enter topic for debate: ")
    log_message(logger, f"Topic: {topic}")

    # Initialize state
    initial_state = {
        "topic": topic,
        "current_round": 1,
        "arguments": [],
        "memory": "",
        "winner": None,
        "log": []
    }

    # Create and run graph
    graph = create_graph()
    result = graph.invoke(initial_state)

    # Output results
    print("Starting debate between Scientist and Philosopher...")
    for arg in result["arguments"]:
        print(arg)
    print(f"[Judge] Summary of debate:\n{result['memory']}")
    print(f"[Judge] Winner: {result['winner']}")

    # Log final state
    log_message(logger, f"Final winner: {result['winner']}")
    log_message(logger, f"Full log: {result['log']}")

if __name__ == "__main__":
    main()
