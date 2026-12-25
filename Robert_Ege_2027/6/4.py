from turtle import *
lt(90)
rt(270)
m = 25
speed(1000)
tracer(0)
for x in range(2):
    fd(8 * m)
    rt(120)
rt(120)
for x in range(2):
    rt(120)
    fd(3 * m)
    rt(240)
rt(240)
for x in range(2):
    fd(14 * m)
    rt(120)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(4, 'red')
done()
