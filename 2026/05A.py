def transform(num, s):
    if s == "oct":
        return int(oct(num)[2:])
    elif s == "bksp":
        return 0 if num < 10 else int(str(num)[:-1])
    elif s[0] == "*":
        return num * int(s[1])
    elif s[0] == "/":
        return num // int(s[1])
    elif len(s) == 1:
        return int(str(num) + s[0])
    else:
        return int(str(num).replace(s[0], s[3]))


inp, vis = input().replace("[", "").replace("]", "").split(), set([0])
for _ in range(3):
    vis = set(transform(num, s) for num in vis for s in inp)
print(sum(vis))
