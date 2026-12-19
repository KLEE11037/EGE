from turtle import *
tracer(0)
screensize(200,200)
k = 20
down()
for x in range(7):
    fd(17*k)
    rt(90)
    fd(26*k)
    rt(90)
up()
fd(4*k)
rt(90)
fd(6*k)
lt(90)
down()
for x in range (7):
    fd(100*k)
    rt(90)
    fd(200*k)
    rt(90)
up()
for x in range(-20,20):
    for y in range (-20, 20):
        setpos(x*k,y*k)
        dot(3,)
exitonclick()







answer = 294

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(6, 63, answer, '35495f83adcdab84ab446b313a3e0cb4'))