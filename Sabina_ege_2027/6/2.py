from turtle import *
lt(90)
speed(1000)
tracer(0)
m = 20
for x in range(4):
    fd(2 * m)
    rt(90)
up()
fd(10 * m)
lt(180)
down()
for x in range(4):
    fd(23 * m)
    rt(90)
    fd(3 * m)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(4, 'pink')
done()