import sys
from collections import defaultdict

inp = [i.strip().split("-") for i in sys.stdin.readlines()]

adj = defaultdict(list)

for x, nei in inp:
    for y in nei.split(","):
        adj[x].append(y)
        adj[y].append(x)

q = [i for i in adj if len(adj[i]) == 2]
vis = set(q)

for x in q:
    for y in adj[x]:
        if y not in vis:
            vis.add(y)
            q.append(y)

print(q[-1])
