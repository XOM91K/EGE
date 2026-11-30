import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)
@lru_cache(5000)
def F(n):
    if n==1:
        return 1
    if n>1:
        return (n-1)*F(n-1)
for x in range(1, 3000):
    F(x)
print((F(2024)//7-F(2023))/F(2022))