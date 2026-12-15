import re
s = open('/Users/zarif/Downloads/153_1.txt').readline()
m = re.findall(r'(?:NPO|PNO)+', s)
print(len(max(m, key=len)) // 3)