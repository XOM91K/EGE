import itertools
ct = 0
for x in set(itertools.product('ДИОНИСИЙ', repeat=6)):
    x = ''.join(x)
    if ('Д' not in x and 'Н' in x) or ('Н' not in x and 'Д' in x):
        if 'ДД' not in x and 'ИИ' not in x and 'ОО' not in x and 'НН' not in x and 'СС' not in x and 'ЙЙ' not in x:
            ct += 1
print(ct)