import sys

inp, s = "r" + sys.stdin.read().strip(), "roygbv"
print(sum((((s.find(inp[i + 1]) - s.find(inp[i])) % 6 + 5) % 6) + 1 for i in range(len(inp) - 1)))
