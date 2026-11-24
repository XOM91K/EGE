s = [int(d) for d in open(r'1663.txt')]

ans= []

for x in range(len(s) - 2):
    c1 = s[x]
    c2 = s[x + 1]
    c3 = s[x + 2]
    if (c1 % 40 == 15 and c2 % 40 == 15 and c3 % 40 != 15) or (c1 % 40 == 15 and c3 % 40 == 15 and c2 % 40 != 15) or (c3 % 40 == 15 and c2 % 40 == 15 and c1 % 40 != 15):
        #if ((c1 % 7 == 0 or c2 % 7 == 0) and c3 %7 != 0) or ((c1 % 7 == 0 or c3 % 7 == 0) and c2 % 7 != 0) or ((c3 % 7 == 0 or c2 % 7 == 0) and c1 %7 != 0) or (c1 % 7 != 0 and c2 % 7 != 0 and c3 % 7 != 0):
        k = 0
        if c1 % 7 == 0:
            k += 1
        if c2 % 7 == 0:
            k += 1
        if c3 % 7 == 0:
            k += 1
        if k <= 2:
            sm = sum([d for d in [c1,c2,c3] if d % 40 != 15])
            ans.append(sm)
print(len(ans), sum(ans))