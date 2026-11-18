for x in range(10000, 100000):
    s = str(x) # s 2324
    if x % 7 == 0:
        if int(s[-1]) % 2 != 0:
            #if sum(map(int, s)) < 25:
            if int(s[0]) + int(s[1]) + int(s[2]) + int(s[3]) + int(s[4]) < 25:
                print(x, int(s[0]) + int(s[1]) + int(s[2]) + int(s[3]) + int(s[4]))