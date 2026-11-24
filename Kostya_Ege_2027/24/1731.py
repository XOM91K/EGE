import re
s = open('/Users/zarif/Downloads/1731_1.txt').readline()
s = s.replace('A', '#').replace('E', '#').replace('O', '#').replace('U', '#').replace('Y', '#')
s = s.split('02')
mxln = []
for x in range(len(s) - 20):
    ln = 0
    for y in range(21):
        if '#' in s[x + y] and y != 20:
            ln = 0
            break
        ln += len(s[x + y])
    if '#' in s[x + 20]:
        ln -= len(s[x + 20]) - s[x + 20].index('#') - 1
    mxln.append(ln)
print(max(mxln))
# s = s.replace('02','#')
# print(s[:1000])
# m = re.findall(r'[^OIUYEA]*(?:#[^OIUYEA]*){20}[OIUYEA]',s)
# print(max(m, key=len))