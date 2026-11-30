import re
s = open(r"/Users/zarif/Downloads/1332_1.txt").readline()
m = re.findall(r"(?=((?:(?:[7-9][0789]*|0)[-*])+(?:[7-9][0789]*|0)))", s)
print(len(max(m, key = len)))