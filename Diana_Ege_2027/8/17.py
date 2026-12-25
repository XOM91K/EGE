import itertools
k = 0
for x in itertools.product(sorted('КАЧЕЛИ'), repeat=6):
    x = ''.join(x)
    k += 1
    if k % 2 == 0 and x[0] != 'Ч' and x[0] != 'Л' and x.count('И') == 1 and x.count('Л') == 2:
        print(k, x)