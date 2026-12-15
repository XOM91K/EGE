import functools
@functools.lru_cache(3000)
def F(n):
    if n <= 2:
        return 2
    if n > 2:
        return F(n - 1) + F(n - 2) + (-1) ** n * n
for x in range(1, 3000):
    F(x)
print(F(2034) - F(2033) - F(2031) - F(2030))