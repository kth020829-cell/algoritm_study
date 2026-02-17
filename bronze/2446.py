a = int(input())

for i in range(a,0,-1):
    if i == 1:
        break
    print(' '*(a-i),end='')
    print('*'*(2*i-1))
    

for i in range(a):
    print(' '*(a-i-1),end='')
    print('*'*(2*i+1))
