a = int(input())
L =[]
for i in range(a):
    l = list(map(int,input().split()))
    L.append(l)

for i in L:
    su = 0
    for j in range(1,len(i)):
        su += i[j]
    me = su/(len(i)-1)
 
    count = 0
    for x in range(1,len(i)):
        if i[x] > me:
            count += 1
    rat = (count/(len(i)-1))
    rat = round(rat,6)
    print(f"{rat:.3%}")
