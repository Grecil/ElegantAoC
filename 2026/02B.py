import sys

inp, s = sorted("r" + sys.stdin.read().strip(), key="rvbgyo".find), "roygbv"
print(sum((((s.find(inp[i + 1]) - s.find(inp[i])) % 6 + 5) % 6) + 1 for i in range(len(inp) - 1)))
