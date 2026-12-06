import re
s = open('/Users/zarif/Downloads/1731_1.txt').readline().replace('02', '#')
m = re.findall(r'(?=((?:[^EOIUYA#]*#){20}[^EOIUYA#]*[AEOIUY]))', s)
print(max(m, key=len))
print(len(max(m, key=len)) + 20)