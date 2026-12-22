from itertools import *
s = 'ГРСМ'
g = 'ЕАИ'
count = 0
for n in product(s,g,s,g,s,g,s):
    word = ''.join(n)
    if len(set(word))==7:
        count+=1
for n in product(g,s,g,s,g,s,g):
    word = ''.join(n)
    if len(set(word))==7:
        count+=1
print(count)
