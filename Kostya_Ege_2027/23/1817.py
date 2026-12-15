from functools import lru_cache
@lru_cache(1000000)
def f(x,y):
    if x > y:
        return 0
    if x == y:
        return 1
    if x < y:
        if str(x)[-1] == '0' or str(x)[-1] == '1':
            return f(x+1,y)
        else:
            return f(x+1,y) + f(x*int(str(x)[-1]),y)
print(f(24,150))