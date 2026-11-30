def mn(d):
    l = []
    x = 2
    while x * x <= d:
        while d % x == 0:
            l.append(x)
            d //= x
        x += 1
    if d > 1:
        l.append(d)
    return l
for x in range(4_000_001, 10 ** 7):
    l = mn(x)
    if len(l) == 3 and all(['3' in str(x) and '5' in str(x) for x in l]):
        print(x, max(l))
