# 31631, also 31570
from collections import defaultdict as ddict

G = ddict(list)
for s1, s2, s3 in [ln.split() for ln in open('t23-31631.txt')]:
    b, e, w = int(s1), int(s2), float(s3)
    G[b].append((e, w))

src = 1
F = ddict(int, {src: 1})
C = ddict(int, {src: 1})
while len(F) > 0:
    newF = ddict(int)
    for b, c in F.items():
        for e, _ in G[b]:
            newF[e] = newF[e] + c
            C[e] = C[e] + c
    F = newF

print(C[100])
