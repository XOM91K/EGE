def dels(d):
    l = []
    for x in range(1, int(d ** 0.5) + 1):
        if d % x == 0:
            l.append(x)
            l.append(d // x)
    return sorted(set(l))
d = []
ct = 0
for x in range(10_000, 31623):
    x = x ** 2
    if x % 2 == 0:
        dls = dels(x)
        if len(dls) == 39:
            d.append([x, max([d for d in dls if d % 2 != 0])])
            ct += 1
        if ct == 5:
            break
ct = 0
for x in range(31622, 9999, -1):
    x = x ** 2
    if x % 2 == 0:
        dls = dels(x)
        if len(dls) == 39:
            d.append([x, max([d for d in dls if d % 2 != 0])])
            ct += 1
        if ct == 5:
            break
for x in sorted(d):
    print(*x)




