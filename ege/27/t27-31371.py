import math
import fnmatch

def centroid(stars):
    C = None
    mind = 0
    for *p, _ in stars:
        d = sum(math.dist(p, pp) for *pp, _ in stars)
        if C is None or d < mind:
            mind = d
            C = p
    return C

def filter(stars):
    return [(*p, c) for *p, c in stars if fnmatch.fnmatch(c, 'O?VI')]

def solve(fname, varA):
    clusters = [[], []] if varA else [[], [], []]
    for ln in open(fname):
        a, b, c = ln.replace(',', '.').split()
        x, y = float(a), float(b)

        if varA:
            cl_idx = 0 if y < 6 else 1
        else:
            cl_idx = 0 if y < 4 else (1 if x < 8 else 2)
        clusters[cl_idx].append((x, y, c))

    print('Clusters size: ', [len(a) for a in clusters])

    ccents = [centroid(stars) for stars in clusters]
    if varA:
        A2 = min(math.dist(p, pp) for *p, _ in filter(clusters[0]) for *pp, _ in filter(clusters[1]))
        print(f'A1: {10000 * math.dist(ccents[0], ccents[1])}')
        print(f'A2: {10000 * A2}')
    else:
        idx = list(enumerate(math.dist((0, 0), pp) for pp in ccents))
        idx.sort(key = lambda tt: tt[1])
        closest, farest = idx[0][0], idx[2][0]
        B1 = len(filter(clusters[closest]))
        B2 = len(filter([(*p, c) for *p, c in clusters[farest] if math.dist(p, ccents[farest]) <= 0.9]))
        print('B1:', B1)
        print('B2:', B2)

solve('27_A_31371.txt', True)
solve('27_B_31371.txt', False)
