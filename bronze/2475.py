A,B,C,D,E = map(int, input().split())
L = [A,B,C,D,E]
a = 0
for i in L:
    a += i ** 2
    i + 1
print(a%10)