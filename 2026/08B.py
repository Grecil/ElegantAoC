from math import isqrt


def prev(x):
    if x < len(seed):
        return seed[x]
    y = x - len(seed)
    k = (isqrt(1 + 8 * y) - 1) // 2
    return prev(k * (k + 5) // 2 - y)


seed, st, ln = input().split()[1], int(input().split()[2]) + int(1e14), int(input().split()[2])

print("".join(prev(i) for i in range(st - 1, st + ln - 1)))
