def strn(n, base):
    if n == 0:
        return '0'
    r = ''
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    while n > 0:
        d = n % base
        n = n // base
        r += digits[d]
    return r[::-1]

print(strn(555, 17), strn(555, 2))
