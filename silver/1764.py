a,b = map(int,input().split())
S = set()
L = []

for i in range(a):
    c = input()
    S.add(c)

for i in range(b):
    d = input()
    if d in S:
        L.append(d)

print(len(L))
for i in sorted(L):
    print(i)