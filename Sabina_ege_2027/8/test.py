import itertools
# for x in itertools.product('СЛОН', repeat=4):
#     x = ''.join(x)
#     print(x)
for x in itertools.permutations('СЛОН', r=4):
    x = ''.join(x)
    print(x)