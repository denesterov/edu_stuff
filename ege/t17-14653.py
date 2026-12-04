import math

A = [int(s) for s in open('t17-14653.txt')]

min17 = sum(sorted(i for i in A if i > 0 and i % 17 == 0)[:2])
max69 = max(i for i in A if abs(i) % 100 == 69)

cnt, minsqr2 = 0, 10000 ** 5
for row in zip(A, A[1:], A[2:], A[3:]):
    t3 = sum(1 for i in row if len(str(abs(i))) == 3)
    d18 = sum(1 for i in row if i % 18 == 0)
    if t3 == 2 and d18 == 1:
        if sum(row) % min17 == 0 and math.prod(row) <= max69 * max69:
            cnt += 1
            minsqr2 = min(minsqr2, sum(row) * sum(row))

print(cnt, minsqr2)
