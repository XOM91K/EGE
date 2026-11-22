import re
s = open('1.txt').read()
m = re.findall(r'(\w\w\w\w)\.data\.mc-textures\.', s)
m = m[::2]
print(bytes.fromhex(''.join(m)))