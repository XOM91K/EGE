# 1270
l = [[int(d) for d in x.split()] for x in open('5.txt')]
print(l)
sl = {}
for x in l:
    if x[0] not in sl:
        sl[x[0]] = []
    sl[x[0]].append(x[1])
print(sl)