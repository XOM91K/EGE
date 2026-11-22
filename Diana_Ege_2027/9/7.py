l = [[int(d) for d in x.split()] for x in open(r'7.txt')]
ct = 0
for x in l:
    x = sorted(x)
    povt2 = [d for d in x if x.count(d) == 2]
    povt1 = [d for d in x if x.count(d) == 1]
    if len(povt2) == 2 and len(povt1) == 2 and x[3] < x[0] + x[1] + x[2]:
        ct += 1
print(ct)
