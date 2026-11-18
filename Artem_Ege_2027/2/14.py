print('0')
print ('x y z w')
for x in range (0, 2):
    for y in range(0, 2):
        for z in range(0, 2):
            for w in range(0, 2):
                if (((x <= y) or (z == x)) and (w <= z)) == 0:
                    print(x, y, z, w)
print('1')
print ('x y z w')
for x in range (0, 2):
    for y in range(0, 2):
        for z in range(0, 2):
            for w in range(0, 2):
                if (((x <= y) or (z == x)) and (w <= z)) == 1:
                    print(x, y, z, w)
