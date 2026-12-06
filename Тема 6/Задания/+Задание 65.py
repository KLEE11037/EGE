from turtle import *
tracer(0)
k = 20
down()
for i in range(2):
    fd(23*k)
    rt(90)
    fd(10*k)
    rt(90)
up()
fd(3*k)
lt(90)
fd(12*k)
rt(90)
down()
for i in range(2):
    fd(9*k)
    rt(90)
    fd(32*k)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50,50):
        goto(x*k,y*k)
        dot(3)
exitonclick()









answer = 110

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(6, 65, answer, '5f93f983524def3dca464469d2cf9f3e'))