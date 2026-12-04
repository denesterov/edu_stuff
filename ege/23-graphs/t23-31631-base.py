# 31631, also 31570

G = {}
E = set()
for s1, s2, s3 in [ln.split() for ln in open('t23-31570.txt')]:
    b, e, w = int(s1), int(s2), float(s3)
    G.setdefault(b, []).append((e, w))
    E.add((b, e))

print(f'Nodes: {len(set(G.keys()))}')
print(f'Edges: {sum(len(L) for L in G.values())}')
print(f'Uniq edges: {len(E)}')
print(f'Avg edges per node: {sum(len(L) for L in G.values()) / len(G)}')
print(f'Max edges per node: {max(len(L) for L in G.values())}')

src = 1001
F = {src: 1}
C = {src: 1}
dest = 1202
while len(F) > 0:
    newF = {}
    total_ticks = 0
    for b, c in F.items():
        for e, _ in G.get(b, []):
            newF[e] = newF.get(e, 0) + c
            C[e] = C.get(e, 0) + c
    print(len(F), len(C))
    F = newF

print(C[dest])
