l = [[d for d in x.split()] for x in open('31131.txt')]
#Напишите программу для обработки журнала работы сервера и
# с её помощью определите идентификатор клиентского устройства,
# с которого на сервер был передан наибольший суммарный объём
# данных не позднее 11:59:59, а также сумму объёмов двух наибольших
# резервных копий специального раздела (в Кбайт).
# 11:59:59
# 10:15:15
sl = {}
disks = [23218]
# 140000

for x in range(len(l)):
    l[x] = [l[x][0], int(l[x][1]), int(l[x][2])]
l = sorted(l, key=lambda d: d[0])
for x in l:
    print(x)
for x in l:
    x[0] = [int(d) for d in x[0].split(':')]
    if x[0][0] <= 11 and x[0][1] <= 59 and x[0][2] <= 59:
        if x[1] not in sl:
            sl[x[1]] = 0
        sl[x[1]] += x[2]
        if disks[-1] - x[2] < 0:
            disks.append(140000)
        disks[-1] -= x[2]
print(max(list(sl.items()), key=lambda d: d[1]))

