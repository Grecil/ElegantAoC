import sys
from collections import defaultdict

inp = sys.stdin.read().strip().replace(",", " ").splitlines()

coords, adj, bw = {}, defaultdict(list), defaultdict(list)

for s in inp:
    if "at" in s:
        u, _, _, x, y = s.split()
        coords[u] = (int(x), int(y))
    elif "from" in s:
        u, _, x, y, _, v = s.split()
        adj[v].append((u, int(x), int(y)))
        adj[u].append((v, -int(x), -int(y)))
    else:
        u, _, _, v, _, w = s.split()
        bw[u].append((v, u, w))
        bw[v].append((v, u, w))
        bw[w].append((v, u, w))

q = [*coords.keys()]
for u in q:
    for v, x, y in adj[u]:
        if v not in coords:
            coords[v] = (coords[u][0] + x, coords[u][1] + y)
            q.append(v)
    for v, u, w in bw[u]:
        if v in coords and u in coords and w not in coords:
            coords[w] = (2 * coords[u][0] - coords[v][0], 2 * coords[u][1] - coords[v][1])
            q.append(w)
        elif v not in coords and u in coords and w in coords:
            coords[v] = (2 * coords[u][0] - coords[w][0], 2 * coords[u][1] - coords[w][1])
            q.append(v)
        elif v in coords and u not in coords and w in coords:
            coords[u] = ((coords[v][0] + coords[w][0]) // 2, (coords[v][1] + coords[w][1]) // 2)
            q.append(u)

print(*coords["SHOVEL"], sep=",")
