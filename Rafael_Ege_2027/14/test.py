def v45(d):
    s = []
    while d > 0:
        s.append(d % 45)
        d //= 45
    return s[::-1]
for x in range(1, 1000):
  g = 6 ** 2030 + 6 ** 100 - x
  g = v45(g)
  if g.count(33) > 17:
    print(g.count(33))