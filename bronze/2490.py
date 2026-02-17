a, b, c, d = map(int, input().split())
q, w, e, r = map(int, input().split())
A, B, C, D = map(int, input().split())

F = [a,b,c,d]
S = [q,w,e,r]
T = [A,B,C,D]

ALL = [F,S,T]
for i in ALL:
    x = 0
    for j in i:
        if j == 0:
            x+=1
    if x == 0:
        print('E')
    elif x == 1:
        print('A')
    elif x == 2:
        print('B')
    elif x == 3:
        print('C')
    else:
        print('D')