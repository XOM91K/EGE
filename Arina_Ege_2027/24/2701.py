s = open('/Users/zarif/Downloads/24-2.txt').readline()
# 21...
s = s.split('BC')
mnln = []
for x in range(len(s) - 3498):
    ln = 0
    for y in range(0, 3499):
        ln += len(s[x + y])
    mnln.append(ln)
print(min(mnln) + 3500 * 2)