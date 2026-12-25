def dels(d):
    l = []
    for i in range(1, int(d ** 0.5) + 1):
        if d % i == 0:
            l.append(i)
            l.append(d // i)
    return sorted(set(l))
ans = []
for N in range(10000, 31623):
    N = N ** 2
    dls = dels(N)
    if len(dls) == 39 and N % 2 == 0:
        print(N, max([d for d in dls if d % 2 != 0]))



