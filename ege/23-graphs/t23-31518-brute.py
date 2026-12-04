G = [(int(s1), int(s2), float(s3)) for s1, s2, s3 in [ln.split() for ln in open('t23-31518.txt')]]
D = [0.0, 0.0] + [1e10] * 999
for _ in range(len(D)):
    for b, e, w in G:
        D[e] = min(D[e], D[b] + w)
print(D[100])
