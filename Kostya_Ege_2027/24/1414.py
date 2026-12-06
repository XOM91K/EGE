s = open('/Users/zarif/Downloads/1414_1.txt').readline()
s = s.split('T')
mxln = []
for x in range(len(s) - 100):
    ln = 0
    for y in range(0, 101):
        ln += len(s[x + y])
    mxln.append(ln)
print(max(mxln) + 100)
# import re
# m = re.findall(r'(?=((?:[^T]*T){100}[^T]*))',s)
# print(len(max(m,key=len)))