G = [[] for _ in range(1001)]
for s1, s2, s3 in [ln.split() for ln in open('t23-31518.txt')]:
    b, e, w = int(s1), int(s2), float(s3)
    G[b].append((e, w))

distances = [0.0, 0.0] + [1e10] * 999

front = {1}
while len(front) > 0:
    next_front = set()
    for n in front:
        for e, l in G[n]:
            distances[e] = min(distances[e], distances[n] + l)
            next_front.add(e)
    front = next_front

print(distances[100])
