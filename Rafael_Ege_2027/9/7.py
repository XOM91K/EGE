l = [[int(d) for d in x.split()] for x in open('7.txt')]
k = 0
for x in l:
    k += 1
    chet = [d for d in x if d % 2 == 0]
    nechet = [d for d in x if d % 2 != 0]
    if len(chet) == len(nechet):
        p = sorted(x)
        if p[0] + p[-1] == p[1] + p[-2] == p[2] + p[-3]:

            print(k, x)