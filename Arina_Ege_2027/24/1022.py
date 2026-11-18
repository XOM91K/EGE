import re
s = open('/Users/zarif/Downloads/1022_1.txt').readline().replace('FSRQ', '#')
m = re.findall(r'(?=((?:[^#]*#){80}[^#]*))', s)
print(max(m, key=len))
print(len(max(m, key=len)) + 80 * 3)