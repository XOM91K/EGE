import re
s = open('/Users/zarif/Downloads/1171_1.txt').readline()

ans = re.findall(r"(?=((?:[12349]\d*|0)(?:[-*](?:[12349]\d*|0))+))", s)
print(max(ans, key=len))
print(len(max(ans, key=len)))