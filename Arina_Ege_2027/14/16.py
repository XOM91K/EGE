def v25(d):
    l = []
    while d > 0:
        l.append(d % 25)
        d //= 25
    return l[::-1]
for x in range(1, 2501):
    c = 25 ** 150 + 25 ** 100 - x
    c = v25(c)
    if c.count(0) > 51:
        print(x, c.count(0))