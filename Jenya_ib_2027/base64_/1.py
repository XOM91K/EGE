l = open('1.tzt').readlines()
l = set(l)
l = sorted(l)
del l[2]
print(l)
import base64
for x in l:
    x = x.strip()
    print(base64.b64decode(x[6:]).decode(), end='')

