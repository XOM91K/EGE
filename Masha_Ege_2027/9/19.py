l = [[int(d) for d in x.split()] for x in open('19.txt')]
ct = 0
for x in l:
    povt2 = [y for y in x if x.count(y) == 2]
    povt1 = [y for y in x if x.count(y) == 1]
    if len(povt2) == 4 and len(povt1) == 2:
        if sum(set(povt2)) < sum(povt1):
            ct += 1
print(ct)