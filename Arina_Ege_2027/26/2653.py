l = [[d for d in x.split()] for x in open('2653.txt')]
for x in range(len(l)):
    l[x] = [l[x][0], int(l[x][1]), int(l[x][2])]
print(l)
sl = {}
for x in l:
    if x[1] not in sl:
        sl[x[1]] = []
    sl[x[1]].append([x[0], x[-1]])
print(sl)
for x in sl:
    sl[x].append(sum([d[-1] for d in sl[x]]))
t = list(sl.items())
t = list(filter(lambda d: d[1][-1] <= 150_000 and d[1][-1] > 100000, t)) # буду просто d[1][-1] > 100000 подбирать чтобы найти более лучшее число, за несколько итерацией я это смогу.
t = sorted(t, key=lambda d: -d[1][-1])
for x in t:
    print(x[0], x[1][-1])
# i = 0
# rezerv = [[0]]
# while i < len(l):
#     if sum(rezerv[-1]) + l[i][-1] <= 140_000:
#         rezerv[-1].append(l[i][-1])
#     else:
#         rezerv.append([l[i][-1]])
#     i += 1
# print(rezerv)
m = 140000
# sl = {}
# for x in l:
#     if x[1] not in sl:
#         sl[x[1]] = []
#     sl[x[1]].append([x[0], x[-1]])
#l = sorted(l, key=lambda d)
# l = list(filter(lambda d: int(d[0][:2]) >= 12, l))

# print(sl)
# for x in sl:
#     sl[x].append(sum([d[-1] for d in sl[x]]))
# t = list(sl.items())
# t = list(filter(lambda d: d[1][-1] <= 150_000 and d[1][-1] > 100000, t))
# t = sorted(t, key=lambda d: -d[1][-1])
# for x in t:
#     print(x[0], x[1][-1])