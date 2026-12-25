def v27(d):
    s = []
    while d > 0:
        s.append(d % 27)
        d //= 27
    return s[::-1]
for x in range(1, 27000):
    c = 6 * 27 ** 9 + 5 * 27 ** 6 + 27 ** 3 - x
    #c = str(c)
    c = v27(c)
    if c.count(0) > 4:
        print(x, c.count(0))