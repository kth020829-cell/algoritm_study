a =int(input())

L = []
for i in range(a):
    l = list(input())
    L.append(l)


for i in L:
    stack = []
    a = []
    for j in i:
        if j =='(':
            stack.append(i)
        elif len(stack) == 0:
            if j == ')':
                print('NO')
                a.append('NO')
                break
        else:
            del stack[-1]
    if 'NO' in a:
        continue
    elif len(stack) == 0:
        print('YES')
    else:
        print('NO')