import re
s = open('kriptominer.txt').read()
m = re.findall(r', CPU: (\d\d\d\.\d)', s)
m = [float(x) for x in m]
print(sum(m))