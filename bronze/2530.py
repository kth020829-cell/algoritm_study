a, b, c = map(int, input().split())
d = int(input())

Q = a*3600 + b*60 + c + d
h = Q//3600
m = (Q//60) - (h*60)
s = Q%60

if h >= 24:
    h = h%24
    print(h,m,s)
else:
    print(h,m,s)

    