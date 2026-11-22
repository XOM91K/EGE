l = [[int(d) for d in x.split()] for x in open('8.txt')]
ct = 0
for x in l:
    x = sorted(x)
    if 2 * (x[-1] + x[-2]) > 3 * (x[0] + x[1] + x[2]):
        dv5 = [d for d in x if d % 10 == 5]
        if len(dv5) >= 2:
            print(x)
            ct += 1
print(ct)