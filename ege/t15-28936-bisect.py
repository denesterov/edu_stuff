r = 486*5 + 10
xy = [(x, y) for x in range(r) for y in range(r)]

def f(A, x, y):
    return (x * y < A) or (5 * x < y) or (486 <= x)

def fa(A):
    return all([f(A, x, y) for x, y in xy])

a1 = 0
a2 = 1_200_000

f1 = fa(a1)
f2 = fa(a2)
assert f1 != f2

while a2 > a1 + 1:
    aa = (a2 + a1) // 2
    ff = fa(aa)
    if ff == f2:
        f2 = ff
        a2 = aa
    else:
        f1 = ff
        a1 = aa
    print(f'{a1} - {a2} ({f1} / {f2})')
