from turtle import *
speed(1000)
screensize(1920, 1080)
tracer(0)
lt(90)
m = 15
for x in range(4):
    fd(28 * m) # 20
    rt(90)
    fd(26 * m) # 19
    rt(90)
up()
fd(8 * m)
rt(90)
fd(7 * m)
lt(90)
down()
for x in range(4):
    fd(67 * m)
    rt(90)
    fd(98 * m)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(3, 'red')
done()