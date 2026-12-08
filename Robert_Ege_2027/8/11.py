import itertools
ct = 0
for x in itertools.product(sorted('КОТБУС'), repeat=8):
    x = ''.join(x)
    # СКОТБУ
    # УБТКОС
    if 'КОТ' in x and x[0] != 'О' and x[0] != 'У':
        ct += 1
print(ct)