def transform(num, s):
    if s == "oct":
        return int(oct(num)[2:])
    elif s == "bksp":
        return num // 10
    elif s[0] == "*":
        return num * int(s[1])
    elif s[0] == "/":
        return num // int(s[1])
    elif len(s) == 1:
        return int(str(num) + s[0])
    else:
        return int(str(num).replace(s[0], s[3]))


inp, q, vis = input().replace("[", "").replace("]", "").split(), [0], set([0])
for num in q:
    for s in inp:
        tmp = transform(num, s)
        if tmp not in vis and tmp < 10000:
            vis.add(tmp)
            q.append(tmp)
print(sum(vis))
