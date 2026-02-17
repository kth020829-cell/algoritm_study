a = int(input())

L = set(range(1,a+1))

if a < 100:
    print(len(L))
else:
    for i in range(100,a+1):
        t = str(i)
        if int(t[0])-int(t[1]) != int(t[1])-int(t[2]):
            L.remove(i)
    print(len(L))
