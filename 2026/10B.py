import sys
from collections import defaultdict
from heapq import heappop, heappush
from math import inf


def h(state):
    return max(dist[p] for p in state)


dirs = ((0, 1), (1, 0), (0, -1), (-1, 0))
ans = 1
for s in sys.stdin.read().strip().split("\n\n"):
    grid = {(i, j): c for i, row in enumerate(s.splitlines()) for j, c in enumerate(row) if c != "#"}
    start = tuple(p for p, c in grid.items() if c == "@")
    q = [p for p, c in grid.items() if c == "S"]
    dist = defaultdict(lambda: inf, {p: 0 for p in q})
    for i, j in q:
        for p in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if p in grid and p not in dist:
                dist[p] = dist[i, j] + 1
                q.append(p)

    heap = [(h(start), 0, start)]
    vis = defaultdict(lambda: inf, {start: 0})
    while heap:
        _, moves, cur = heappop(heap)
        if moves != vis[cur]:
            continue
        if h(cur) == 0:
            ans *= moves
            break

        for di, dj in dirs:
            new = set(cur)
            for i, j in reversed(cur) if di + dj > 0 else cur:
                p = i + di, j + dj
                if p in grid and p not in new:
                    new.remove((i, j))
                    new.add(p)
            new = tuple(sorted(new))
            if moves + 1 < vis[new]:
                vis[new] = moves + 1
                heappush(heap, (moves + 1 + h(new), moves + 1, new))

print(ans)
