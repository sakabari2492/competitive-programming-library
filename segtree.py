# 区間加算・区間合計値
n, q = map(int, input().split())
a = list(map(int, input().split()))

# サイズの決定
size = 1
while size < n:
    size *= 2

# 初期化
data = [0] * (size * 2)
lazy = [(False, 0) for _ in range(size * 2)]

for i in range(n):
    data[i + size] = a[i]

for i in range(size)[::-1]:
    data[i] = data[i * 2] + data[i * 2 + 1]


# 最下位の1ビットに対応する値
def lowbit(x):
    return x & -x


# 区間の境界をまたぐ祖先を列挙（上から順）
def anc(l, r):
    l += size
    r += size
    ll = (l // lowbit(l)) // 2
    rr = (r // lowbit(r)) // 2

    s = set()
    while ll > 0:
        s.add(ll)
        ll //= 2
    while rr > 0:
        s.add(rr)
        rr //= 2

    return sorted(s)


# lazyを子へ反映
def lazy_down(i):
    if not lazy[i][0]:
        return

    x = lazy[i][1]
    length = size >> i.bit_length()

    lazy[i * 2] = (True, lazy[i * 2][1] + x)
    data[i * 2] += x * length

    lazy[i * 2 + 1] = (True, lazy[i * 2 + 1][1] + x)
    data[i * 2 + 1] += x * length

    lazy[i] = (False, 0)


# 子のdataから親のdataを再計算
def data_up(i):
    data[i] = data[i * 2] + data[i * 2 + 1]


# 区間取得：[l, r) の合計値
def range_get(l, r):

    # ① 境界の祖先のlazyを上から下へ反映
    ancestors = anc(l, r)
    for i in ancestors:
        lazy_down(i)

    # ② 区間を覆うノードを集約
    l_sum = 0
    r_sum = 0
    l += size
    r += size

    while l < r:
        if l & 1:
            l_sum += data[l]
            l += 1
        if r & 1:
            r -= 1
            r_sum += data[r]
        l //= 2
        r //= 2

    return l_sum + r_sum


# 区間更新：[l, r) に x を加算
def range_upd(l, r, x):

    # ① 境界の祖先のlazyを上から下へ反映
    ancestors = anc(l, r)
    for i in ancestors:
        lazy_down(i)

    # ② 区間を覆うノードのdata・lazyを更新
    l += size
    r += size
    length = 1

    while l < r:
        if l & 1:
            lazy[l] = (True, lazy[l][1] + x)
            data[l] += x * length
            l += 1
        if r & 1:
            r -= 1
            lazy[r] = (True, lazy[r][1] + x)
            data[r] += x * length
        l //= 2
        r //= 2
        length *= 2

    # ③ 境界の祖先のdataを下から上へ再計算
    for i in reversed(ancestors):
        data_up(i)


# 点更新：a[i] を x に変更
# 通常のセグ木として使う場合のみ
def point_upd(i, x):
    i += size
    data[i] = x

    while i > 1:
        i //= 2
        data_up(i)


# 使用例
# range_upd(1, 4, 5)     # a[1:4] に5を加算
# print(range_get(0, n)) # 全体の合計値
