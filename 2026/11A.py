import sys

acc = 2026
for row in sys.stdin.read().splitlines():
    acc = eval(row[6:] + " else acc" * ("if" in row))
print(acc)
