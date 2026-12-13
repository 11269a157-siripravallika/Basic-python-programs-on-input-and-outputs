from collections import deque

def bfs(graph, start):
    visited = set()
    order = []
    q = deque([start])
    visited.add(start)

    while q:
        u = q.popleft()
        order.append(u)

        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                q.append(v)

    return order


# Sample undirected graph
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

print("Adjacency List:", graph)

start = input("Enter start node (A-F): ").strip().upper()

print("BFS Traversal:", " -> ".join(bfs(graph, start)))
