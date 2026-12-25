from turtle import *
lt(90)
speed(1000)
tracer(0)
m = 10
for x in range(3):
    fd(45 * m)
    rt(90)
    fd(13 * m)
    rt(90)
up()
fd(-2 * m)
rt(90)
fd(4 * m)
lt(90)
down()
for x in range(4):
    fd(76 * m)
    rt(90)
    fd(72 * m)
    rt(90)
up()
for x in range(-70,70):
    for y in range(-70,70):
        goto(x * m,y * m)
        dot(3,'blue')
done()