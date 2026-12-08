import itertools
ct = 0
for x in itertools.product ('0123456789ABCDEFGHIJKLMNO', repeat=4):
    x = ''.join(x)
    if x[0] != '0':
        × = x.rеplaсe('6','z')
x = x.replace('H',
'z')
x = x.replace ('I',
'z')
x = x.replace('J',
'z')
x = x.replace('K',
'z')
x = x.replace('L',
'z')
× = x.replace('М', 'Z')
x = x.replace('N',
'z')
x = x. replace ('0',
'Z'）
ct += 1
print (x)
print (ct)