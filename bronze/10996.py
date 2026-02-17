a = int(input())

for j in range(a*2): 
    if j%2==0:
        for i in range(1,a+1):
            if i == a:
                if i%2==0:
                    print(' ',end = '\n')
                else:
                    print('*',end = '\n')            
            elif i%2==0:
                print(' ',end='')
            else:
                print('*',end='')

    else:
        for i in range(1,a+1):
            if i == a:
                if i%2==0:
                    print('*',end = '\n')
                else:
                    print(' ',end = '\n')
            elif i%2==0:
                print('*',end='')
            else:
                print(' ',end='')