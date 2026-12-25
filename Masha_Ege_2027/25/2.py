import fnmatch
for x in range(206, 10 ** 8, 206):
    if fnmatch.fnmatch(str(x), '123*56'):
        if int(str(x)[-4]) % 2 != 0 and int(str(x)[-3]) % 2 == 0:
            print(x, x // 206)


