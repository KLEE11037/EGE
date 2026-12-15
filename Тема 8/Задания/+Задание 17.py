from itertools import product
e = '2468'
o = '1357'
count = 0
for num in product(e,o,e,o,e,o,e,o,e,o,e):
    s=''.join(num)
    if all(s.count(d)<=4 for d in set(s)):
        count+=1
for num in product(o,e,o,e,o,e,o,e,o,e,o):
    s=''.join(num)
    if all(s.count(y)<=4 for y in set(s)):
        count+=1
print(count)








answer = 8200800
#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(8, 17, answer, 'd67d496249f30f93dd6a7a6d84701d60'))