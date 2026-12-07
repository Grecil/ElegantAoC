import sys
from collections import defaultdict
from z3 import FreshReal, Solver

inp = sys.stdin.read().strip().replace(",", " ").splitlines()
coord, solver = defaultdict(lambda: (FreshReal(), FreshReal())), Solver()

for s in inp:
    if "at" in s:
        u, _, _, x, y = s.split()
        rhs = int(x), int(y)
    elif "from" in s:
        u, _, x, y, _, v = s.split()
        rhs = [a + b for a, b in zip(coord[v], (int(x), int(y)))]
    else:
        u, _, _, v, _, w = s.split()
        rhs = [(a + b) / 2 for a, b in zip(coord[v], coord[w])]
    solver.add(*(a == b for a, b in zip(coord[u], rhs)))

solver.check()
print(*(solver.model().eval(c) for c in coord["X"]), sep=",")
