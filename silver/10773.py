a = int(input())
l = []
for i in range(a):
    b = int(input())
    if b != 0:
        l.append(b)
    elif len(l) == 0:
        continue
    else:
        del l[-1]

s = 0
for i in l:
    s += i

print(s)
