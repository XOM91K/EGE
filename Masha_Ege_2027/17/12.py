l = [int(x) for x in open('12.txt')]
mx16 = max([y for y in l if str(y)[-2:] == '16' and len(str(abs(y))) == 4])
mx = []
for x in range(len(l) - 2):
    k = 0
    if str(l[x])[-2:] == '16' and len(str(abs(l[x]))) == 4:
        k += 1
    if str(l[x + 1])[-2:] == '16' and len(str(abs(l[x + 1]))) == 4:
        k += 1
    if str(l[x + 2])[-2:] == '16' and len(str(abs(l[x + 2]))) == 4:
        k += 1
    if k >= 1:
        if l[x] + l[x + 1] + l[x + 2] > mx16:
            mx.append(l[x] + l[x + 1] + l[x + 2])
print(len(mx), max(mx))