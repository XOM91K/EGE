import string
print(string.ascii_lowercase)
for x in '0123456789abcdefghijklmnopqrst':
    for y in '0123456789abcdefghijklmnopqrst':
        c1 = int(f'B{y}{x}6R94E{x}', 30)
        c2 = int(f'M{y}KGN{x}', 30)
        if (c1 + c2) % 10 == 0:
            if y == '4':
                print(x, (c1 + c2) / 10)