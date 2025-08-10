import networkx as nx

def build_graph(graph_dict):
    G = nx.DiGraph()
    for node, deps in graph_dict.items():
        for dep in deps:
            G.add_edge(dep, node)  # edge from dependency → node
    return G

def remove_cycles(G):
    while True:
        try:
            nx.find_cycle(G, orientation='original')
        except nx.NetworkXNoCycle:
            break
        cycles = list(nx.simple_cycles(G))
        if cycles:
            first_cycle = cycles[0]
            G.remove_edge(first_cycle[0], first_cycle[1])
    return G

def topological_order(G):
    return list(nx.topological_sort(G))
