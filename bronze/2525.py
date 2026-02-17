A,B = map(int, input().split())
a = int(input())

if (A*60+B+a)//60 >= 24:
    print(((A*60+B+a)//60) % 24, (A*60+B+a) % 60)
else:
    print((A*60+B+a)//60, (A*60+B+a)%60)