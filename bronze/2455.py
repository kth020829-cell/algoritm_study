a, b = map(int, input().split())
c, d = map(int, input().split())
e, f = map(int, input().split())
g, h = map(int, input().split())

Q = 0
L = [a,b,c,d,e,f,g,h]
l = []
count = 0
for i in L:
    if count%2 == 0:
        Q -= i
        l.append(Q)
    else:
        Q += i
        l.append(Q)
    count += 1
print(max(l))