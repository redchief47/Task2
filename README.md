# Multi-Agent Debate DAG using LangGraph

This project implements a debate simulation system using LangGraph where two AI agents (Scientist and Philosopher) engage in a structured argument over a user-provided topic.

## Installation

1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Set up OpenAI API key in `.env` file: `OPENAI_API_KEY=your_key_here`

## How to Run

1. Run the CLI: `python main.py`
2. Enter a debate topic when prompted.
3. The system will simulate 8 rounds of debate and declare a winner.

## Node and DAG Structure

- **UserInputNode**: Accepts the debate topic.
- **AgentA (Scientist)** and **AgentB (Philosopher)**: Alternate making arguments.
- **MemoryNode**: Summarizes and updates debate memory after each round.
- **JudgeNode**: Reviews the debate and declares a winner.

The DAG flows: UserInput -> AgentA -> Memory -> AgentB -> Memory -> ... (8 rounds) -> Judge.

## DAG Diagram

Run `python generate_dag.py` to generate `debate_dag.png`.

## Log File

All messages are logged to `debate_log.txt`.
