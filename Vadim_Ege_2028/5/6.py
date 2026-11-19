for N in range(1, 10000):
    R = bin(N)[2:]
    if R.count('1') % 2 == 0:
        R += '0'
        R = '10' + R[2:]
    else:
        R = '11' + R[2:] + '0'
    R = int(R, 2)
    if N > 27 and R <= 56:
        print(R)