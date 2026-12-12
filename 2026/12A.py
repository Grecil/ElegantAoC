import sys
from collections import defaultdict
from heapq import heappop, heappush
from math import inf


def expand(grid):
    n, m = len(grid), len(grid[0])
    grid = {(i, j): c for i, row in enumerate(grid) for j, c in enumerate(row) if c != "#"}
    doors = [(0, m // 2), (n // 2, 0), (n // 2, m - 1), (n - 1, m // 2)]
    tab = []
    for sd, (si, sj) in enumerate(doors):
        heap = [(0, si, sj, sd)]
        dist = defaultdict(lambda: inf, {(si, sj, sd): 0})
        while heap:
            c, i, j, d = heappop(heap)
            if c != dist[i, j, d]:
                continue
            for nd, (ni, nj) in enumerate(((i + 1, j), (i, j + 1), (i, j - 1), (i - 1, j))):
                nc = c + tabs[grid[i, j]][d][3 - nd] + 1
                if (ni, nj) in grid and nc < dist[ni, nj, nd]:
                    dist[ni, nj, nd] = nc
                    heappush(heap, (nc, ni, nj, nd))
        tab.append([min(dist[i, j, k] + tabs[grid[i, j]][k][d] for k in range(4)) for d, (i, j) in enumerate(doors)])
    return tab


recs, tabs = {}, {".": [[0] * 4 for _ in range(4)]}
for room in sys.stdin.read().strip().split("\n\n\n"):
    name, rec, mun = room.split("\n\n")
    recs[name[6]], tabs[name[6]] = rec.splitlines(), expand(mun.splitlines())

for _ in range(9):
    tabs = {name: expand(grid) for name, grid in recs.items()}

print(tabs["T"][1][2])
