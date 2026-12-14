def warflo(g):
    n = len(g)
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]

    for i in range(n):
        d[i][i] = 0
        for j, c in g[i]:
            d[i][j] = min(d[i][j], c)

    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])

    return d
