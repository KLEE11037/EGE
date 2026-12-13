from turtle import *
tracer(0)
k = 20
x = 31
down()
fd((x+2)*k)
for i in range(4):
    fd(x*k)
    rt(90)
    fd((x+2)*k)
rt(90)
fd((2*x)*k)
for i in range (4):
    rt(90)
    fd((3*x-1)*k)
up()
for x in range(-10, 10):
    for y in range(-10, 10):
        setpos(x*k,y*k)
        dot(5,)
done()






answer = 31

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(6, 61, answer, 'aab3238922bcc25a6f606eb525ffdc56'))