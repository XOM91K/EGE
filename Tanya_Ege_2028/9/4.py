l = [[int(d) for d in x.split()] for x in open('4.txt')]
k = 0
for x in l:
    k += 1
    povt3 = [d for d in x if x.count(d) == 3]
    if len(povt3) == 6:
        if sum(povt3) / 6 > sum(x) - sum(povt3):
            print(k, x)