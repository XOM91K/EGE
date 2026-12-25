from turtle import*
lt(90)
tracer(0)
m=15
for x in range (8):
    fd(16 * m)
    rt(90)
    fd(21 * m)
    rt(90)
up()
fd(8 * m)
rt(90)
fd(8 * m)
lt(90)
down()
for x in range(8):
    fd(53 * m)
    rt(90)
    fd(71 * m)
    rt(90)
up()
for x in range(-80,80):
    for y in range(-80,80):
        goto(x*m,y*m)
        dot(3,"blue")
done()