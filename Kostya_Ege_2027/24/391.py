import re
s = open('/Users/zarif/Downloads/391_1.txt').readline().replace('AXMM', '#')
m = re.findall(r'[^#]+', s)
print(max(m, key=len))
print(len(max(m, key=len)) + 6 )