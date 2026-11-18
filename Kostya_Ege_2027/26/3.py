l = [[int(d) for d in x.split()] for x in open('3.txt')]
l = sorted(l)
sl = {}
for x in l:
    if x[0] not in sl:
        sl[x[0]] = []
    sl[x[0]].append(x[1])
print(sl)
mxct = []

for x in sl:
    ct = 1
    sl[x] = sorted(sl[x])
    for y in range(len(sl[x]) - 1):
        if sl[x][y + 1] - sl[x][y] == 1:
            ct += 1
            mxct.append(ct)
        else:
            ct = 1
mx = max(mxct)
print(mx)
for x in sl:
    sl[x] = sorted(set(sl[x]))
    for y in range(len(sl[x]) - 1):
        if sl[x][y + 1] - sl[x][y] == 1:
            ct += 1
            if ct == mx:
                print(x)
        else:
            ct = 1