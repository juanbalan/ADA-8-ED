def floyd(grafo):
    nodos = list(grafo.keys())
    n = len(nodos)

    dist = {i: {j: grafo[i].get(j, float('inf')) for j in nodos} for i in nodos}

    for k in nodos:
        for i in nodos:
            for j in nodos:
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist
