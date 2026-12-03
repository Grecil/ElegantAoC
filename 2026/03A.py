import sys

inp = sys.stdin.read().strip().splitlines()
n, m = len(inp), len(inp[0])
ans = 0
for ln in range(1, min(n, m)):
    for i in range(n - ln):
        for j in range(m - ln):
            ans += inp[i][j] == inp[i + ln][j] == inp[i][j + ln] == inp[i + ln][j + ln] == "#"
print(ans)
