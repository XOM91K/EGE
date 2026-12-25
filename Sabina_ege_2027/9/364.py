l = [[int(d) for d in x.split()] for x in open('364.txt')]
ct = 0
for x in l:
    kr3 = [d for d in x if d % 3 == 0]
    if len(kr3) == 3:
        if max(x) - min(x) <= sum(kr3):

            print(x)
            ct += 1
print(ct)