import sys

s = sys.stdin.read().strip().replace("\n", "")

for x in range(1, len(s) + 1):
    if all(len(set(s[y::x]) - {"?"}) < 2 for y in range(x)):
        print(x)
        break
