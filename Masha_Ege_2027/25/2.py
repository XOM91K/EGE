# 357
import fnmatch
for x in range(2627, 10 ** 9, 2627):
    if fnmatch.fnmatch(str(x), '7*53?3*1'):
        print(x, sum(map(int, str(x))))