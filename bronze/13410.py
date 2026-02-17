a, b = map(int,input().split())

L = []
for i in range(1,b+1):
    c = str(a*i)
    l = list(c)
    l.reverse()
    final = int(''.join(l))
    L.append(final)
print(max(L))
    