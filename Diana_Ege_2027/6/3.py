from turtle import*
lt(90)
tracer(0)
m=7
for x in range (3):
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
for x in range(-80,80):
    for y in range(-80,80):
        goto(x*m,y*m)
        dot(2,"blue")
done()