# import re
# s = open('/Users/zarif/Downloads/1088_1.txt').readline()
# m = re.findall(r'', s)
s = open('/Users/zarif/Downloads/1088_1.txt').readline().split('CD')
mxln = []
for x in range(len(s) - 160):
    ln = 0
    for y in range(0, 161):
        ln += len(s[x + y])
    mxln.append(ln)
print(max(mxln) + 2 + 160 * 2)