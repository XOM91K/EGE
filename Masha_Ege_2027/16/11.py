import functools
@functools.lru_cache(None)
def F(n):
    if n <= 2:
        return 2
    if n > 2:
        return F(n - 1) + F(n - 2) + (-1) ** n * (n - 2) ** 2
for x in range(0, 3000):
    F(x)
print(F(2032) - F(2031) - F(2029) - F(2028))