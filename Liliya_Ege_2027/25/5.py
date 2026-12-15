def dels(d):
    l = []
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
            l.append(x)
            l.append(d // x)
    return sorted(set(l))
for x in range(700_001, 10 ** 6):
    dls = dels(x)
    if len(dls) >= 2:
        M = dls[0] + dls[-1]
        if M % 10 == 4:
            print(x, M)