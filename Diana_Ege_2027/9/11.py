l = [[int(d) for d in x.split()] for x in open('11.txt')]
sm = 0
for x in l:
    povt2 = [d for d in x if x.count(d) == 2]
    povt3 = [d for d in x if x.count(d) == 3]
    if len(povt3) == 3 and len(povt2) == 4:
        x = sorted(x)
        ch = x[:4]
        nch = [d for d in ch if d % 2 != 0]
        if len(nch) == 2:
            sm += sum(x)
            print(x)
print(sm)