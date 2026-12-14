# ==== SCC 用テンプレここから ====
# 戻り値:
# groups: 各強連結成分の頂点リスト（トポロジカル順）
# comp[v]: 元の頂点 v が属する成分番号
# dag[c]: 成分 c から移動できる成分番号のリスト
#
# 成分番号はトポロジカル順（辺 c -> to なら c < to）
# 計算量: O(N + M)


def scc(g):
    n = len(g)

    # 逆グラフ
    rg = [[] for _ in range(n)]
    for v in range(n):
        for to in g[v]:
            rg[to].append(v)

    # 1回目DFS：帰りがけ順
    used = [False] * n
    order = []

    for s in range(n):
        if used[s]:
            continue

        st = [(s, 0)]
        used[s] = True

        while st:
            v, i = st.pop()

            if i < len(g[v]):
                st.append((v, i + 1))
                to = g[v][i]

                if not used[to]:
                    used[to] = True
                    st.append((to, 0))
            else:
                order.append(v)

    # 2回目DFS：強連結成分分解
    comp = [-1] * n
    groups = []

    for s in reversed(order):
        if comp[s] != -1:
            continue

        cid = len(groups)
        group = []
        st = [s]
        comp[s] = cid

        while st:
            v = st.pop()
            group.append(v)

            for to in rg[v]:
                if comp[to] == -1:
                    comp[to] = cid
                    st.append(to)

        groups.append(group)

    # 凝縮DAG構築（多重辺除去）
    k = len(groups)
    dag = [[] for _ in range(k)]
    seen = set()

    for v in range(n):
        cv = comp[v]
        for to in g[v]:
            ct = comp[to]

            if cv != ct and (cv, ct) not in seen:
                seen.add((cv, ct))
                dag[cv].append(ct)

    return groups, comp, dag


# ==== SCC 用テンプレここまで ====
