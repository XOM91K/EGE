import re
s = open('/Users/zarif/Downloads/1862_1.txt').readline()
for x in 'ABCDEF':
    s = s.replace(x, '#')
print(s)
# m = re.findall(r'\d*[A-F]\d+', s)
# print(s)
# mx = 0
# for i in range(len(s)):
#     for j in range(i + 1 + mx, len(s)):
#         ct = 0
#         for x in range(10):
#             if s[i:j].count(str(x)) > 0:
#                 ct += 1
#         k = 0
#         for x in 'ABCDEF':
#             k += s[i:j].count(str(x))
#         if ct == 10 and k == 3:
#             mx = max(mx, len(s[i:j]))
#     print(mx)