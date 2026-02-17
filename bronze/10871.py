n,x = map(int, input().split())

a = input()
L = list(a.split())   


for i in L:
    i = int(i)
    if i < x:
        print(i, end=' ')
    else:
        continue