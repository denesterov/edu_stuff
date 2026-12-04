F = {}
G = {}

def f(n):
    if n in F:
        return F[n]
    if n >= 19:
        return f(n - 4) + 3580
    else:
        return 6 * (g(n - 7) - 36)

def g(n):
    if n in G:
        return G[n]
    if n >= 248045:
        return n // 20 + 28
    else:
        return g(n + 9) - 4

for n in range(250000, 1, -1):
    G[n] = g(n)

for n in range(1, 680):
    F[n] = f(n)

print(f(673))
