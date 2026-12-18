n = int(input())
sm = 0
for x in range(n):
    a = int(input())
    if a % 11 == 0 and len(str(a)) == 3 and len(set(str(a))) == 3:
        sm += a
print(sm)