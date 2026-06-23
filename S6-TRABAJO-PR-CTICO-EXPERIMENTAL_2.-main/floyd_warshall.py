def floyd_warshall(grafo):
    nodos = list(grafo.keys())
    n = len(nodos)

    dist = [[float('inf')] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0

    for u in grafo:
        for v, peso in grafo[u].items():
            dist[nodos.index(u)][nodos.index(v)] = peso

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    print("Matriz de distancias minimas:")
    print("     " + "  ".join(f"{n:>4}" for n in nodos))
    for i, fila in enumerate(dist):
        valores = "  ".join(f"{v:>4}" if v != float('inf') else " inf" for v in fila)
        print(f"  {nodos[i]}  {valores}")


grafo = {
    'A': {'B': 3, 'C': 8},
    'B': {'C': 2, 'D': 5},
    'C': {'D': 1},
    'D': {'A': 2}
}

floyd_warshall(grafo)
