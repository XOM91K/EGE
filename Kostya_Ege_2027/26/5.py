# 1270
l = sorted([[int(d) for d in x.split()] for x in open('5.txt')])
s = '*' * 6661
print(s)
for x in l:
    s = s[:x[1] - 1] + 'X' + s[x[1]:]
    if '**' in s:
        print(s.index('**'), x, s)
    # if '**' not in s:
    #     print(x, s)
# sl = {}
# for x in l:
#     if x[0] not in sl:
#         sl[x[0]] = []
#     sl[x[0]].append(x[1])
# print(sl)