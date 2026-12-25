l = [int(x) for x in open('2696.txt')]
mx = max([d for d in l if str(d)[-1] == '5' and len(str(abs(d))) == 4])
mxs = []
for x in range(len(l) - 2):
    c1 = l[x]
    c2 = l[x + 1]
    c3 = l[x + 2]
    k = 0
    if str(c1)[-1] == '5' and len(str(abs(c1))) == 4:
        k += 1
    if str(c2)[-1] == '5' and len(str(abs(c2))) == 4:
        k += 1
    if str(c3)[-1] == '5' and len(str(abs(c3))) == 4:
        k += 1
    if k == 1:
        if c1 + c2 + c3 > mx:
            mxs.append(c1 + c2 + c3)
print(len(mxs), max(mxs))