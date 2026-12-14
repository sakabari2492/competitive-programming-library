# ==== トポロジカルソート用テンプレここから ====
from collections import deque


def topo_sort(g):
    n = len(g)
    indeg = [0] * n

    for v in range(n):
        for to in g[v]:
            indeg[to] += 1

    q = deque(v for v in range(n) if indeg[v] == 0)
    order = []

    while q:
        v = q.popleft()
        order.append(v)

        for to in g[v]:
            indeg[to] -= 1
            if indeg[to] == 0:
                q.append(to)

    if len(order) != n:
        return None

    return order


# ==== トポロジカルソート用テンプレここまで ====
