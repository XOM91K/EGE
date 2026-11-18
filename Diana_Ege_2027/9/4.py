l = [[int(d) for d in x.split()] for x in open('4.txt')]
ct = 0
# 2 2 4 4 30 35
for x in l:
    povt1 = [d for d in x if x.count(d) == 1]
    povt2 = [d for d in x if x.count(d) == 2]
    if len(povt2) == 4 and len(povt1) == 2:
        if sum(povt2) / 2 < sum(povt1):
            print(x)
            ct += 1
print(ct)