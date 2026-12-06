import itertools
ct = 0
for x in itertools.product('0123456', repeat=6):
    x = ''.join(x)
    if x[0] != '0' and x.count('0') == 1:
        x = x.replace('2', '#')
        x = x.replace('4', '#')
        x = x.replace('6', '#')
        if x.count('#') % 2 == 0:
            ct += 1
print(ct)