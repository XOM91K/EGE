# def mn(d):
#     l = []
#     c = 2
#     while c*c <= d:
#         while d%c == 0:
#             if c%11==0:
#                 l.append(c)
#             d//=c
#         c+=1
#     if d > 1:
#         l.append(d)
#     return set(l)
def is_prime(d):
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
            return False
    return d > 1
def dels(d):
    l = []
    for x in range(2, int(d ** 0.5) + 1):
        if d % x == 0:
            if str(x)[-1] == '7' and is_prime(x):
                l.append(x)
            if str(d // x)[-1] == '7' and is_prime(d // x):
                l.append(d // x)
    return sorted(set(l))

for x in range(750000, 1, -1):
    f = dels(x)
    if len(f) > 0:
        f = sum(f) // len(f)
        if f % 111 == 0:
            print(x, f)