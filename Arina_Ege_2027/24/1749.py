import re
s = open(r"/Users/zarif/Downloads/1739_1.txt").readline()
m = re.findall(r"(?=((?:\((?:[1-9][0-9]*[^05]|[1-46-9])[+-](?:[1-9][0-9]*[05]|5|0)\))+))", s)
print(len(max(m, key = len)))
print(max(m, key = len))