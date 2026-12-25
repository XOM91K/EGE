l = [[int(d) for d in x.split()] for x in open('12.txt')]
ct = 0
for x in l:
    povt2 = [d for d in x if x.count(d) == 2]
    povt1 = [d for d in x if x.count(d) == 1]
    if len(povt2) == 4 and len(povt1) == 3:
        if (min(povt1) + max(povt1)) / 2 < max(povt2):
            ct += 1
print(ct)