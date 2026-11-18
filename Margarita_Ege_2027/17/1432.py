l = [int(x) for x in open('1432.txt')]
mn = []
mn12 = min([d for d in l if d % 12 == 0 and d > 0])
for x in range(len(l) - 2):
    c1 = l[x]
    c2 = l[x + 1]
    c3 = l[x + 2]
    if (len(str(abs(c1))) == 5 and c1 % 506 == 0) or (len(str(abs(c2))) == 5 and c2 % 506 == 0) or (len(str(abs(c3))) == 5 and c3 % 506 == 0):
        if abs(c1 * c2 * c3) % 100 == mn12:
            mn.append(abs(c1 + c2 + c3))
print(len(mn), min(mn))