l = open('/Users/zarif/Downloads/24.txt').readline().split('BC')
mxln = []
for x in range(len(l) - 180):
    ln = 0
    for y in range(0, 181):
        ln += len(l[x + y])
    mxln.append(ln)
print(max(mxln) + 2 + 180 * 2)