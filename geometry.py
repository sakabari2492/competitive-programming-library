# 点Cが直線ABの左側なら正、右側なら負、直線上なら0
def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


# 線分ABとCDが交差するか（端点・重なりを含む）
def intersect(a, b, c, d):
    p = cross(a, b, c) * cross(a, b, d)
    q = cross(c, d, a) * cross(c, d, b)

    if p > 0 or q > 0:
        return False

    if p == 0 and q == 0:
        for i in range(2):
            if max(min(a[i], b[i]), min(c[i], d[i])) > min(
                max(a[i], b[i]), max(c[i], d[i])
            ):
                return False

    return True
