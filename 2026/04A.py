import sys

inp, ans = sys.stdin.read().strip().splitlines(), 0

for s in inp:
    for x in range(1, len(s) + 1):
        if all(len(set(s[y::x]) - {"?"}) < 2 for y in range(x)):
            ans += x
            break

print(ans)
