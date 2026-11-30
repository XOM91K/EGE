import itertools
ct =0
for x in set(itertools.permutations('ПАРИЖАНКА', r=9)):
    x = ''.join(x)
    x = x.replace('А', '#')
    x = x.replace('И', '#')
    if x.count('##') == 1:
        print(x)
        ct += 1
print(ct)