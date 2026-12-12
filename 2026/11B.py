import sys

cur = [(2026, 2026)]
for row in sys.stdin.read().strip().splitlines()[::-1]:
    expr, _, cond = row[6:].partition(" if ")
    inv = eval("lambda acc: " + expr.replace("acc +", "acc -"))
    bounds = [(-float("inf"), float("inf"))]
    if cond:
        y = eval(cond[6:])
        bounds = [(-float("inf"), y - 1), (y, float("inf"))] if "<" in cond else [(y + 1, float("inf")), (-float("inf"), y)]

    new = []
    for l, r in cur:
        candidates = [sorted((inv(l), inv(r))), (l, r)]
        for (a, b), (lo, hi) in zip(candidates, bounds):
            a, b = max(a, lo), min(b, hi)
            if a <= b:
                new.append((a, b))

    cur = []
    for l, r in sorted(new):
        if cur and l <= cur[-1][1] + 1:
            cur[-1] = (cur[-1][0], max(cur[-1][1], r))
        else:
            cur.append((l, r))

print(sum(r - l + 1 for l, r in cur))
