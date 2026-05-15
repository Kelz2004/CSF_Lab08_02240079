
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

visited = set()

def dfs(vertex):
    if vertex not in visited:
        print(vertex, end=" ")
        visited.add(vertex)

        for neighbor in graph[vertex]:
            dfs(neighbor)

print("DFS Traversal starting from A:")
dfs('A')