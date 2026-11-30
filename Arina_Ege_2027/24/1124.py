import re
s = open('/Users/zarif/Downloads/1124_1.txt').readline()
m = re.findall(r"(?=((?:(?:[1-9][0-9]*[05]|0|5)[+*])+(?:[1-9][0-9]*[05]|0|5)))", s)
print(len(max(m, key = len)))