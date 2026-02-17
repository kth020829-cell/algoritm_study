# 각 자리수 합 구하는 함수
def sum_int(x):
    su = 0 #자리수 합 값
    for i in range(len(str(x))):
        b = x%10
        x = int(x/10)
        su += b
        if x<=0:
            break
    return(su)

L = set(range(1,10001))

for i in range(1,10001):
    t = str(i)
    a = int(t) + sum_int(int(t))
    if a in L:
        L.remove(a)
for i in L:
    print(i)