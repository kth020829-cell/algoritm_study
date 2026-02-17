a = int(input())

l = []
for i in range(a):
    x = list(input())
    l.append(x)
L =[]
for i in l:
    su = 0
    ad = 0
    for j in i:
        if j=='X':
            su += 0
            ad = 0
        elif j=='O':
            ad += 1
            su += ad
    L.append(su)

for i in L:
    print(i)
