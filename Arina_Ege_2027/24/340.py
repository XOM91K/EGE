import re
s = open('/Users/zarif/Downloads/340_1.txt').readline()
m = re.findall(r"(?:[^AEYUIO][AEYUIO])+[^AEYUIO]|(?:[AEYUIO][^AEYUIO])+[AEYUIO]", s)
print(len(max(m, key=len)))