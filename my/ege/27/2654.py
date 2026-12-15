import math
l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
for x in range(len(l)):
    l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
    e = (1 / 2) * l[x][-2] * (l[x][2] ** 2 + l[x][3] ** 2)
    l[x].append(e)
l = sorted(l, key=lambda d: d[-1])
clusters = [[]]
start = l[0][-1]
for x in l:
    if x[-1] - start > 2:
        clusters.append([])
        start = x[-1]
    clusters[-1].append(x)
mx_rast = 0
for cluster in clusters:
    for p1 in cluster:
        for p2 in cluster:
            if p1[-2] == 'II' and p2[-2] == 'II':
                mx_rast = max(mx_rast, math.dist(p1[:2], p2[:2]))
Q1 = mx_rast * 10000
print(int(Q1))
mx_e = 0
for cluster in clusters:
    mn_s = 10 ** 10
    centroid = []
    for c in cluster:
        s = 0
        for p in cluster:
            s += abs(c[-1] - p[-1])
        if s < mn_s:
            mn_s = s
            centroid = c
    mx_e = max(mx_e, centroid[-1])
Q2 = mx_e * 10000
print(int(Q2))



# l = [[d for d in x.split()] for x in open('2654.txt')]
# for x in l:
#     print(x)
# --
# l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
# for x in range(len(l)):
#     l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
#     print(l[x])
# --
# l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
# for x in range(len(l)):
#     l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
#     e = (1 / 2) * l[x][-2] * (l[x][2] ** 2 + l[x][3] ** 2)
#     l[x].append(e)
#     print(l[x])
# l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
# for x in range(len(l)):
#     l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
#     e = (1 / 2) * l[x][-2] * (l[x][2] ** 2 + l[x][3] ** 2)
#     l[x].append(e)
# l = sorted(l, key=lambda d: d[-1])
# print(l)
# l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
# for x in range(len(l)):
#     l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
#     e = (1 / 2) * l[x][-2] * (l[x][2] ** 2 + l[x][3] ** 2)
#     l[x].append(e)
# l = sorted(l, key=lambda d: d[-1])
# clusters = [[]]
# start = l[0][-1]
# for x in l:
#     if x[-1] - start > 2:
#         clusters.append([])
#         start = x[-1]
#     clusters[-1].append(x)
# print(len(clusters))
# import math
# l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
# for x in range(len(l)):
#     l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
#     e = (1 / 2) * l[x][-2] * (l[x][2] ** 2 + l[x][3] ** 2)
#     l[x].append(e)
# l = sorted(l, key=lambda d: d[-1])
# clusters = [[]]
# start = l[0][-1]
# for x in l:
#     if x[-1] - start > 2:
#         clusters.append([])
#         start = x[-1]
#     clusters[-1].append(x)
# mx_rast = 0
# for cluster in clusters:
#     for p1 in cluster:
#         for p2 in cluster:
#             mx_rast = max(mx_rast, math.dist(p1[:2], p2[:2]))
# Q1 = mx_rast * 10000
# print(Q1)
# import math
# l = [[d for d in x.replace(',', '.').split()] for x in open('2654.txt')]
# for x in range(len(l)):
#     l[x] = [float(l[x][0]), float(l[x][1]), float(l[x][2]), float(l[x][3]), float(l[x][4]), l[x][5]]
#     e = (1 / 2) * l[x][-2] * (l[x][2] ** 2 + l[x][3] ** 2)
#     l[x].append(e)
# l = sorted(l, key=lambda d: d[-1])
# clusters = [[]]
# start = l[0][-1]
# for x in l:
#     if x[-1] - start > 2:
#         clusters.append([])
#         start = x[-1]
#     clusters[-1].append(x)
# mx_rast = 0
# for cluster in clusters:
#     for p1 in cluster:
#         for p2 in cluster:
#             if p1[-2] == 'II' and p2[-2] == 'II':
#                 mx_rast = max(mx_rast, math.dist(p1[:2], p2[:2]))
# Q1 = mx_rast * 10000
# print(int(Q1))
# mx_e = 0
# for cluster in clusters:
#     mn_s = 10 ** 10
#     centroid = []
#     for c in cluster:
#         s = 0
#         for p in cluster:
#             s += abs(c[-1] - p[-1])
#         if s < mn_s:
#             mn_s = s
#             centroid = c
#     mx_e = max(mx_e, centroid[-1])
# Q2 = mx_e * 10000
# print(int(Q2))