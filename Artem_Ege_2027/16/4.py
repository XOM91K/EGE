import functools
@functools.lru_cache(5000)
def F(n):
    if n > 30:
        return F(n - 6) + 2048
    if n <= 30:
        return 3 * (G(n - 5) + 13)
@functools.lru_cache(5000)
def G(n):
    if n >= 221337:
        return 2 * n + 50
    if n < 221337:
        return G(n + 11) - 48
for x in range(222000, 0, -1):
    G(x)
for x in range(0, 10000):
    F(x)
print(F(5078))