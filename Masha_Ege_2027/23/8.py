def f(x, y):
    if x < y or x == 24:
        return 0
    if x == y:
        return 1
    if x > y:
        if x > 9:
            return f(x - 1, y) + f(int(x ** 0.5), y) + f(int(str(x)[:-1]), y)
        else:
            return f(x - 1, y) + f(int(x ** 0.5), y)
print(f(602,7))