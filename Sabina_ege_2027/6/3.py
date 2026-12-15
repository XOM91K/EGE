from turtle import *
lt(90)
speed(1000)
tracer(0)
m = 10
for x in range(4):
    fd(27 * m)
    rt(90)
    fd(21 * m)
    rt(90)
up()
fd(3 * m)
rt(90)
fd(7 * m)
lt(90)
down()
for x in range(4):
    fd(73 * m)
    rt(90)
    fd(91 * m)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(4, 'red')
done()

