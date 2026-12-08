def f(n,a,s):
    if n>a or n==s:
        return 0
    if n==a:
        return 1
    return f(n+1,a,s) + f(n*2,a,s) +f(n*3,a,s)

result_1 = f(9,24,0) * f(24,81, 0)
result_2 = f(9,27,24)*f(27,81,24)
print(result_1 + result_2)




answer = 142

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(13, 1301, answer, 'a8baa56554f96369ab93e4f3bb068c22'))
