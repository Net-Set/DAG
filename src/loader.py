import json

def load_json(path: str):
    with open(path) as f:
        raw_data = json.load(f)
    # Convert list of objects to adjacency list
    graph = {}
    for item in raw_data:
        node = item["NodeID"]
        deps = item["DependencyID"] if isinstance(item["DependencyID"], list) else []
        graph[node] = deps
    return graph

def load_txt(path: str):
    graph = {}
    with open(path) as f:
        for line in f:
            node, deps = line.strip().split(':')
            graph[int(node)] = list(map(int, deps.split(','))) if deps else []
    return graph
