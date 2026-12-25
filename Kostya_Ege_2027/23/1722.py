def f(x, y, c):
    if x < y:
        return 0
    if x == 40 or x == 30 or x == 20:
        c += 1
    if x == y and c >= 2:
        return 1
    if x == y and c < 2:
        return 0
    if x > y:
        return f(x - 1, y, c) + f(x - 3, y, c) + f(x // 3, y, c)
print(f(49, 12, 0))