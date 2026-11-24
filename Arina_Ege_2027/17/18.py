import math
l = [int(x) for x in open('18.txt')]
mn = []
for x in range(len(l) - 1):
    if l[x] % 2 != l[x + 1] % 2:
        if math.gcd(l[x], l[x + 1]) == 1:
            mn.append(l[x] + l[x + 1])
print(len(mn), min(mn))