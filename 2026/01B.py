import sys
from collections import Counter
from math import prod

print(prod(k for k, v in Counter(map(int, sys.stdin.read().strip().split())).most_common()[-3:]))
