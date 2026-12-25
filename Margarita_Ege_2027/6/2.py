from turtle import *
speed(1000)
tracer(0)
left(90)
m = 10
for x in range(6):
    fd(27 * m)
    rt(90)
    fd(45 * m)
    rt(90)
up()
bk(19 * m)
rt(90)
fd(22 * m)
lt(90)
down()
for x in range(7):
    fd(29 * m)
    rt(90)
    fd(36 * m)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(4, 'red')
done()