def f(s, p):
    if s >= 471 and (p == 2 or p == 4):
        return 1
    elif s < 471 and p == 4:
        return 0
    elif s >= 471 and p<4:
        return 0
    if p % 2 == 0:
        return f(s+4, p+1) and f(s+7, p+1) and f(s*4, p+1)
    else:
        return f(s + 4, p + 1) or f(s + 7, p + 1) or f(s * 4, p + 1)
for s in range(1, 471):
    if f(s, 0):
        print(s)