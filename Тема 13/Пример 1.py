def f(n, a):
    if n>a or n ==15:
        return 0
    if n == a:
        return 1
    return f(n+1,a)+f(n+3,a)+f(n*3,a)

print(f(7,14) * f(14,20))
    