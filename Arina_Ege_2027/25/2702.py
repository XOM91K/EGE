def is_prime(d):
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
           return False
    return d > 1
def dels(d):
    l = []
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
            if is_prime(x):
                l.append(x)
            if is_prime(d // x):
                l.append(d // x)
    return sorted(set(l))
k = 0
for x in range(11_780_294_279, 10 ** 11):
    dls = dels(x)
    if len(dls) > 0:
        M = dls[0] + dls[-1]
        if M > 85_000 and is_prime(M) and str(M).count('67') == 1:
            k += 1
            print(x, M)
            if k == 5:
                break