import itertools
ct = 0
for x in itertools.product('0123456789abcde' , repeat = 8):
    x = ''.join(x)
    if x[0] != '0':
        if x.count('0') == 2 and x.count('a') + x.count('b') + x.count('c') + x.count('d') + x.count('e') <= 4:
            ct += 1
print(ct)
