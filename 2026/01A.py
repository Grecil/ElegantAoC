import sys
from collections import Counter
from math import prod

c = Counter(map(int, sys.stdin.read().strip().split()))

print(prod(sorted(c, key=c.get)[-3:]))
