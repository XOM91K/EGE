import re
s = open('/Users/zarif/Downloads/1554_1.txt').readline()
m = re.findall(r'\d+',s)
print(len(max(m,key=len)))