import math
l = [x.replace(',','.').split() for x in open('2654.txt')]
for x in range(len(l)):
    l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][-1]]
    e = (1 / 2) * l[x][-2] * (l[x][-4] ** 2 + l[x][-3] ** 2)
    l[x].append(e)
clusters = [[], [], [], []]
for x in l:
    if 4 <= x[-1] <= 7:
        clusters[0].append(x)
    elif 10 <= x[-1] <= 15:
        clusters[1].append(x)
    elif 16 <= x[-1] <= 24:
        clusters[2].append(x)
    elif 25 <= x[-1] <= 30:
        clusters[3].append(x)
mx_rast = 0
for cluster in clusters:
    for c1 in cluster:
        for c2 in cluster:
            if c1[-2] == 'II' and c2[-2] == 'II':
                rast = math.dist(c1[:2], c2[:2])
                if rast > mx_rast:
                    mx_rast = rast
print(int(mx_rast * 10000))
centrs = [[], [], [], []]
x = 0
for cluster in clusters:
    sm_rast = 10 ** 10
    for c1 in cluster:
        rast = 0
        for c2 in cluster:
            rast += abs(c1[-1] - c2[-1])
        if rast < sm_rast:
            sm_rast = rast
            centrs[x] = c1
    x += 1
for x in centrs:
    print(int(x[-1] * 10000))