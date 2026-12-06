for N in range(150, 10_000):
    R = bin(N)[2:]
    if R[-3:] == '101':
        R += '0'
    else:
        R = R + '11'
    R = int(R, 2)
    if R > 405 and R < 603:
        print(R)