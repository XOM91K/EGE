import sys, functools
sys.setrecursionlimit(10000000)
@functools.lru_cache(5000)
def F(n):
    if n == 1 or n == 2:
        return 1
    if n > 2:
        return 3 * F(n - 2) + F(n - 1)
for x in range(100, 10000):
    print(F(x + 4) / F(x))
