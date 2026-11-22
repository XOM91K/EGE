l = [[int(d) for d in x.split()] for x in open('9.txt')]
k = 0
for x in l:
    k += 1
    if x[0] <= x[1] <= x[2] <= x[3] <= x[4]:
        print(k, x)