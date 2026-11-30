import functools
@functools.lru_cache(5000)
def F(n):
    if n < 31_054:
        return F(n + 4) + 3020
    if n >= 31_054:
        return 3 * (G(n - 2) - 15)
@functools.lru_cache(5000)
def G(n):
    if n >= 28:
        return G(n - 5) - 15
    if n < 28:
        return 3 * n - 4
for x in range(0, 32000):
    G(x)
for x in range(32000, 0, -1):
    F(x)
print(F(15))