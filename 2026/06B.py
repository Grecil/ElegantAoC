import sys
from collections import defaultdict
from itertools import product
from math import dist


def bfs(x):
    q = [x]
    vis = set(q)
    dist = {x: 0}
    for x in q:
        for y in adj[x]:
            if y not in vis:
                vis.add(y)
                q.append(y)
                dist[y] = dist[x] + 1
    return dist


inp = [i.strip().split("-") for i in sys.stdin.readlines()]

p = ((47, 30), (29, 59), (56, 35))

adj = defaultdict(list)

for x, nei in inp:
    for y in nei.split(","):
        adj[x].append(y)
        adj[y].append(x)

corners = [i for i in adj if len(adj[i]) == 2]
dist1 = bfs(corners[0])
mx = max(dist1.values())
dist2 = bfs(next(i for i in corners[1:] if dist1[i] != mx))
coords = {u: ((dist1[u] + dist2[u] - mx // 2) // 2, (dist1[u] - dist2[u] + mx // 2) // 2) for u in dist1}

q = (coords["1"], coords["2"], coords["3"])

scl = dist(p[1], p[2]) / dist(q[1], q[2])

for cx, cy, flip in product((-1, 1), (-1, 1), (0, 1)):
    transform = lambda qi: (p[1][0] + scl * cx * (qi[flip] - q[1][flip]), p[1][1] + scl * cy * (qi[1 - flip] - q[1][1 - flip]))
    if all(transform(qi) == pi for qi, pi in (zip(q, p))):
        print(transform(coords["2026"]))
