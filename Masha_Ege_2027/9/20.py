l = [[int(d) for d in x.split()] for x in open('20.txt')]
ct = 0
for x in l:
    povt1 = [y for y in x if x.count(y) == 1]
    ch = [y for y in x if y % 2 == 0]
    nch = [y for y in x if y % 2 != 0]
    k = 0
    if len(povt1) == 3:
        k += 1
    if sum(nch) > sum(ch):
        k += 1
    if k == 1:
            ct += 1
print(ct)