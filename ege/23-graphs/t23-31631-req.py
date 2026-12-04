import functools

G = {}
for s1, s2, s3 in [ln.split() for ln in open('t23-31570.txt')]:
    b, e, w = int(s1), int(s2), float(s3)
    if e in G:
        G[e].append((b, w))
    else:
        G[e] = [(b, w)]

@functools.lru_cache(None)
def paths(beg, end):
    if beg == end:
        return 1
    L = G.get(end, [])
    return sum(paths(beg, b) for b, _ in L)

print(paths(1001, 1202))
