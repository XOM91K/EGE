from turtle import *
lt(90)
m = 40
tracer(0)
for x in range(7):
    fd(5 * m)
    lt(72)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(5, 'red')
done()