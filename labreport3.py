def is_safe(vertex, graph, colors, color):
    for neighbor in graph[vertex]:
        if colors[neighbor] == color:
            return False
    return True


def graph_coloring_util(vertex, graph, colors, N, K):
    if vertex == N:
        return True

    for color in range(1, K + 1):
        if is_safe(vertex, graph, colors, color):
            colors[vertex] = color

            if graph_coloring_util(vertex + 1, graph, colors, N, K):
                return True

            colors[vertex] = 0 
    return False


def graph_coloring(graph, N, K):
    colors = [0] * N

    if graph_coloring_util(0, graph, colors, N, K):
        return True, colors
    else:
        return False, None

with open("input.txt", "r") as file:
    N, M, K = map(int, file.readline().split())

    graph = [[] for _ in range(N)]

    for _ in range(M):
        u, v = map(int, file.readline().split())
        graph[u].append(v)
        graph[v].append(u)

possible, result = graph_coloring(graph, N, K)

if possible:
    print(f"Coloring Possible with {K} Colors")
    print(f"Color Assignment: {result}")
else:
    print(f"Coloring Not Possible with {K} Colors")
