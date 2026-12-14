MOD = 998244353
N = 10**6 * 3 + 100

fac = [1] * (N + 1)
inv = [1] * (N + 1)

for i in range(1, N + 1):
    fac[i] = fac[i - 1] * i % MOD

inv[N] = pow(fac[N], MOD - 2, MOD)

for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def ncr(n, r):
    if r < 0 or n < r:
        return 0
    return fac[n] * inv[r] * inv[n - r] % MOD
