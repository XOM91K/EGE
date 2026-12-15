import functools
@functools.lru_cache(5000)
def F(n):
    if n >= 2000:
        return 2000
    if n < 2000 and n % 2 !=0:
        return n * F(n + 1)
    if n < 2000 and n % 2 ==0:
        return n * F(n + 1) / 2

for x in range (2000 , 0 , -1):
    F(x)
print(F(1998) / F(2001))
