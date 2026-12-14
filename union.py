par = [-1] * n


def root(x):
    while par[x] >= 0:
        x = par[x]
    return x


def unite(x, y):
    x, y = root(x), root(y)
    if x == y:
        return x
    if par[x] <= par[y]:
        par[x], par[y] = par[x] + par[y], x
        return x
    else:
        par[x], par[y] = y, par[x] + par[y]
        return y
