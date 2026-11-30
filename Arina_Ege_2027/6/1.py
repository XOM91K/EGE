from turtle import *
lt(90)
speed(1000)
tracer(0)
m = 15
for x in range(8):
    fd(11 * m)
    rt(90)
    fd(25 * m)
    rt(90)
up()
fd(7 * m)
rt(90)
fd(2 * m)
lt(90)
down()
for x in range(8):
    fd(59 * m)
    rt(90)
    fd(71 * m)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(4, 'red')

done()