import functools
@functools.lru_cache(250_000)
def F(n):
    if n < 17:
        return 6
    if n >= 17:
        return (n + 5) * F(n - 9)
for x in range(1, 250_000):
    F(x)
print((F(234_561) // 436 + F(234552) // 218) // F(234534))