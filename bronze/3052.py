l = []
for i in range(10):
    a = int(input())
    l.append(a%42)

s = 0
L = []
for i in l:
    if i in L:
        continue
    else:
        s += 1
        L.append(i)

print(s)
