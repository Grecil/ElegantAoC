import sys

inp = sys.stdin.read().strip().splitlines()
n, m = len(inp), len(inp[0])
ans = 0
for ln in range(1, min(n, m)):
    for i in range(n - ln):
        for j in range(m - ln):
            for rot in range(ln):
                ans += inp[i][j + rot] == inp[i + ln - rot][j] == inp[i + rot][j + ln] == inp[i + ln][j + ln - rot] == "#"
print(ans)
