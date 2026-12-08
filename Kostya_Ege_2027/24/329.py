s = open('/Users/zarif/Downloads/329_1.txt').readline()
for x in range(26, 1, -1):
    for i in range(0, len(s) - x):
        if len(set(s[i: i + x])) == x:
            print(x)
            break
