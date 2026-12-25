l = [[int(d) for d in x.split()] for x in open('163.txt')]
ct = 0
for x in l:
    povt1 = [d for d in x if x.count(d) == 1]
    if len(povt1) == 6:
        x = sorted(x)
        if (x[0] + x[-1]) / 2 < (x[1] + x[2] + x[3] + x[4]) / 4:
            print(x)
            ct += 1
print(ct)