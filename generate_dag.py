from graphviz import Digraph
from graph import create_graph

def generate_dag_diagram():
    dot = Digraph(comment='Debate DAG')

    # Nodes
    dot.node('UI', 'UserInputNode')
    dot.node('A1', 'AgentA (Round 1)')
    dot.node('M1', 'MemoryNode')
    dot.node('B1', 'AgentB (Round 2)')
    dot.node('M2', 'MemoryNode')
    dot.node('A2', 'AgentA (Round 3)')
    dot.node('M3', 'MemoryNode')
    dot.node('B2', 'AgentB (Round 4)')
    dot.node('M4', 'MemoryNode')
    dot.node('A3', 'AgentA (Round 5)')
    dot.node('M5', 'MemoryNode')
    dot.node('B3', 'AgentB (Round 6)')
    dot.node('M6', 'MemoryNode')
    dot.node('A4', 'AgentA (Round 7)')
    dot.node('M7', 'MemoryNode')
    dot.node('B4', 'AgentB (Round 8)')
    dot.node('M8', 'MemoryNode')
    dot.node('J', 'JudgeNode')

    # Edges
    dot.edge('UI', 'A1')
    dot.edge('A1', 'M1')
    dot.edge('M1', 'B1')
    dot.edge('B1', 'M2')
    dot.edge('M2', 'A2')
    dot.edge('A2', 'M3')
    dot.edge('M3', 'B2')
    dot.edge('B2', 'M4')
    dot.edge('M4', 'A3')
    dot.edge('A3', 'M5')
    dot.edge('M5', 'B3')
    dot.edge('B3', 'M6')
    dot.edge('M6', 'A4')
    dot.edge('A4', 'M7')
    dot.edge('M7', 'B4')
    dot.edge('B4', 'M8')
    dot.edge('M8', 'J')

    # Save as dot file instead of rendering to png
    dot.save('debate_dag.dot')
    print("DAG diagram saved as debate_dag.dot (requires Graphviz to render to PNG)")

if __name__ == "__main__":
    generate_dag_diagram()
