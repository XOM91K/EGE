s = open('/Users/zarif/Downloads/24-2.txt').readline().split('BC')
mnln = []
for x in range(len(s) - 2998):
    ln = 0
    for y in range(0, 2999):
        ln += len(s[x + y])
    mnln.append(ln)
print(min(mnln) + 2 * 3000)