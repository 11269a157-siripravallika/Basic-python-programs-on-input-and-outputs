def dfs(graph, start):
    visited = set()
    order = []

    def rec(u):
        visited.add(u)
        order.append(u)

        for v in graph[u]:
            if v not in visited:
                rec(v)

    rec(start)
    return order


def dfs_iterative(graph, start):
    visited, order, stack = set(), [], [start]

    while stack:
        u = stack.pop()

        if u in visited:
            continue

        visited.add(u)
        order.append(u)

        # Push neighbours in reverse to get similar order
        for v in reversed(graph[u]):
            if v not in visited:
                stack.append(v)

    return order


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

print("Graph:", graph)

start = input("Enter start node (A-F): ").strip().upper()

print("DFS (recursive):", " -> ".join(dfs(graph, start)))
print("DFS (stack):", " -> ".join(dfs_iterative(graph, start)))
