from collections import defaultdict, deque

def reverse_graph(graph_dict):
    reverse = defaultdict(list)
    for node, deps in graph_dict.items():
        for dep in deps:
            reverse[dep].append(node)
    return reverse

def find_dependents(graph_dict, start):
    reverse = reverse_graph(graph_dict)
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neigh in reverse[node]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)
    return visited
