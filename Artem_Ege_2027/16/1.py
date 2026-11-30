import functools
@functools.lru_cache(5000)
def F(n):
    if n < 20:
        return n
    if n >= 20:
        return (n - 6) * F(n - 7)
for j in range(19, 50_000):
    F(j)
print((F(47_872) - 290 * F(47_865)) / F(47_858))