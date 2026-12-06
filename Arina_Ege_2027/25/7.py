def dels(d):
    l = []
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
            l.append(x)
            l.append(d // x)
    return sorted(set(l))
l = []
ct = 0
for x in range(1_533_878, 1, -1):
    dls = dels(x)
    if len(dls) > 0:
        F = dls[-1] - dls[0]
        if F > 5000 and F % 1235 == 0:
            l.append([x, F])
            ct += 1
            if ct == 5:
                break
l = l[::-1]
for x in l:
    print(*x)