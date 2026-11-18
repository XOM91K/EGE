l = [[int(d) for d in x.split()] for x in open('6.txt')]
ct = 0
for x in l:
    povt2 = [d for d in x if x.count(d) == 2]
    povt1 = [d for d in x if x.count(d) == 1]
    if len(povt2) == 2 and len(povt1) == 2:
        x = sorted(x)
        if (x[3] +  x[2]) / 2 > x[1] + x[0]:
            if x[3] % x[0] != 0:
                ct += 1
print(ct)