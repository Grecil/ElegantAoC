import sys

c2v = {"-": 3, "F": 5, "7": 6, "L": 9, "J": 10, "|": 12}
cost = {3: 3, 5: 5, 6: 7, 9: 11, 10: 13, 12: 2}
dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
possible = {
    (i, j): set(cost) if c == "." else {c2v[c]}
    for i, row in enumerate(sys.stdin.read().splitlines())
    for j, c in enumerate(row)
    if c != "#"
}

q = list(possible)
for i, j in q:
    new = possible[i, j]
    for k, (di, dj) in enumerate(dirs):
        new = {a for a in new if any((a >> k & 1) == (b >> (k ^ 1) & 1) for b in possible.get((i + di, j + dj), {0}))}
    if new != possible[i, j]:
        possible[i, j] = new
        q.extend((i + di, j + dj) for di, dj in dirs if (i + di, j + dj) in possible)

print(sum((1 + i + 1000 * j) * cost[v.pop()] for (i, j), v in possible.items() if len(v) == 1))
