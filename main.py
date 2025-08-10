from src.loader import load_json
from src.dag import build_graph, remove_cycles, topological_order
from src.dependents import find_dependents

def main():
    # Load graph
    graph = load_json("data/data.json")

    # Build DAG
    G = build_graph(graph)

    # Remove cycles if any
    G = remove_cycles(G)

    # Topological sort
    topo = topological_order(G)
    print("Topological Order:", topo)

    # Find dependents for a given node
    start_node = 0  # change as needed
    deps = find_dependents(graph, start_node)
    print(f"All dependents of {start_node}:", deps)

if __name__ == "__main__":
    main()
