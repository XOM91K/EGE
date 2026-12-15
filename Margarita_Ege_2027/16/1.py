import sys, functools
sys.setrecursionlimit(100000)
@functools.lru_cache(5000)
def F(n):
    if n <= 2:
        return n
    if n > 2:
        return F(n - 1) + F(n - 2) + (-1) ** n * n
for x in range(1, 2050):
    F(x)
print(F(2034) - F(2033) - F(2031) - F(2030))