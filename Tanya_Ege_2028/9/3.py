
l = [[int(d) for d in x.split()] for x in open('3.txt')]
ct = 0
for x in l:
    povt2 = [d for d in x if x.count(d) == 2]
    if len(povt2) == 4:
        if sum(povt2) / 2 < sum(x) - sum(povt2):
            ct += 1
print(ct)