import sys
from collections import defaultdict
from functools import reduce
from operator import and_


class DisjointSetUnion:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.num_sets = n

    def find(self, a):
        acopy = a
        while a != self.parent[a]:
            a = self.parent[a]
        while acopy != a:
            self.parent[acopy], acopy = a, self.parent[acopy]
        return a

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            if self.size[a] < self.size[b]:
                a, b = b, a
            self.num_sets -= 1
            self.parent[b] = a
            self.size[a] += self.size[b]

    def set_size(self, a):
        return self.size[self.find(a)]

    def __len__(self):
        return self.num_sets


c2v = {"-": 3, "F": 5, "7": 6, "L": 9, "J": 10, "|": 12}
cost = {3: 3, 5: 5, 6: 7, 9: 11, 10: 13, 12: 2}
dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
possible = defaultdict(
    lambda: {0},
    {
        (i, j): set(cost) if c == "." else {c2v[c]}
        for i, row in enumerate(sys.stdin.read().splitlines())
        for j, c in enumerate(row)
        if c != "#"
    },
)

ids = {p: i for i, p in enumerate(possible)}
dsu = DisjointSetUnion(len(ids))

while True:
    q = list(ids)
    for i, j in q:
        new = possible[i, j]
        for k, (di, dj) in enumerate(dirs):
            new = {a for a in new if any((a >> k & 1) == (b >> (k ^ 1) & 1) for b in possible[i + di, j + dj])}
        if new != possible[i, j]:
            possible[i, j] = new
            q.extend((i + di, j + dj) for di, dj in dirs if (i + di, j + dj) in ids)

    forced = {p: reduce(and_, possible[p]) for p in ids}
    for i, j in ids:
        for k in (0, 2):
            if forced[i, j] >> k & 1:
                di, dj = dirs[k]
                dsu.union(ids[i, j], ids[i + di, j + dj])
    if len(dsu) == 1:
        break
    roots = defaultdict(int, {p: dsu.find(u) + 1 for p, u in ids.items()})
    for i, j in ids:
        for k, (di, dj) in enumerate(dirs):
            if not (forced[i, j] >> k & 1) and roots[i, j] == roots[i + di, j + dj]:
                possible[i, j] = {a for a in possible[i, j] if not (a >> k & 1)}

print(sum((1 + i + 1000 * j) * cost[possible[i, j].pop()] for i, j in ids))
