import re
s = open('/Users/zarif/Downloads/1753_1.txt').readline()
m = re.findall(r'(?=((?:\w+ )+\w+\.))', s)
print(max(m, key=len))
print(len(max(m, key=len)))