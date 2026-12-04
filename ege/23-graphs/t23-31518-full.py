G = {}

for s1, s2, s3 in [ln.split() for ln in open('t23-31518.txt')]:
    b, e, l = int(s1), int(s2), float(s3)
    if b not in G:
        G[b] = [(e, l)]
    else:
        G[b].append((e, l))

# from 1 to 100
front = {1}
dist = {1: 0.0}
# можно заполнить dist значением 1e10 для всех узлов
while len(front) > 0:
    new_front = set()

    for n in front:
        if n not in G:
            continue
        d0 = dist[n]
        for e, l in G[n]:
            dist[e] = min(d0 + l, dist.get(e, 1e10))
            new_front.add(e)
    front = new_front

print(dist[100])
