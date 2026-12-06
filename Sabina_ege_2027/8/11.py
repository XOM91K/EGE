import itertools
ct = 0
for x in itertools.permutations('ВЕБИНАР', r=7):
    x = ''.join(x)
    x = x.replace('В', '#')
    x = x.replace('Б', '#')
    x = x.replace('Н', '#')
    x = x.replace('Р', '#')
    x = x.replace('Е', '@')
    x = x.replace('И', '@')
    x = x.replace('А', '@')
    if x.count('##') == 0 and x.count('@@') == 0:
        ct += 1
print(ct)