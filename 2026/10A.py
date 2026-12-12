import sys
from collections import defaultdict
from math import inf
from scipy.optimize import linear_sum_assignment


def bfs(s):
    q = [s]
    dist = defaultdict(lambda: inf, {s: 0})
    for i, j in q:
        for p in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if p in grid and p not in dist:
                dist[p] = dist[i, j] + 1
                q.append(p)
    return [dist[p] for p in shelters]


ans = 1
for s in sys.stdin.read().strip().split("\n\n"):
    grid = {(i, j): c for i, row in enumerate(s.splitlines()) for j, c in enumerate(row) if c != "#"}
    shelters = [p for p, c in grid.items() if c == "S"]
    cost = [bfs(p) for p, c in grid.items() if c == "@"]
    r, c = linear_sum_assignment(cost)
    ans *= sum(cost[i][j] for i, j in zip(r, c))

print(ans)
