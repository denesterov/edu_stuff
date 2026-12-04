# 21414
L = 401
for A in range(0, L):
    stop = False
    for x in range(1, L):
        for y in range(1, L):
            # if not ((5 < y) or (x > 32) or (x + 2*y < A)):
            # # 19247
            if not ((y > 400) or (x > 56) or (x - 3 * y < A)):
                stop = True
                break
        if stop:
            break
    if not stop:
        print('A=', A)

# 19247
