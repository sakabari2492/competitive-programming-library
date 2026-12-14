from collections import deque
import sys

sys.setrecursionlimit(10**6)


def max_flow(g, s, t):
    if s == t:
        return 0
    n = len(g)
    h = [[] for _ in range(n)]
    for v in range(n):
        for u, c in g[v]:
            h[v].append([u, c, len(h[u]) + (v == u)])
            h[u].append([v, 0, len(h[v]) - 1])

    ans = 0
    while True:
        lv = [-1] * n
        lv[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for u, c, _ in h[v]:
                if c > 0 and lv[u] < 0:
                    lv[u] = lv[v] + 1
                    q.append(u)
        if lv[t] < 0:
            return ans

        it = [0] * n

        def dfs(v, f):
            if v == t:
                return f
            while it[v] < len(h[v]):
                e = h[v][it[v]]
                u, c, r = e
                if c > 0 and lv[u] == lv[v] + 1:
                    d = dfs(u, min(f, c))
                    if d:
                        e[1] -= d
                        h[u][r][1] += d
                        return d
                it[v] += 1
            return 0

        while d := dfs(s, float("inf")):
            ans += d
