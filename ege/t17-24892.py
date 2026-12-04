A = [int(s) for s in open('17_24892.txt')]

m = max(i for i in A if i < 0 and (999 < -i < 10000) and -i % 9 == 0)

c = 0
ms = 1e10
for x, y in zip(A, A[1:]):
    n = (1 if x < 0 else 0) + (1 if y < 0 else 0)
    if n == 1:
        if x + y > m:
            c += 1
            ms = min(ms, x**2 + y ** 2)
print(c, ms)

