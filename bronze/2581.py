a = int(input())
b = int(input())

#여기부터
x = [True] * (b+1)
x[0] = x[1] = False



for i in range(2,int(b**0.5)+1):
    if x[i]:
        for j in range(i*i,b+1,i):
            x[j] = False
            #여기까지 소수 구하는 함수
L = set()
for i in range(a,b+1):
    if x[i]:
        L.add(i)

if len(L)==0:
    print(-1)
else:
    print(sum(L))
    print(min(L))

 