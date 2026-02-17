A,B = map(int, input().split())
b = max(A, B)
a = min(A, B)
print(int(((b-a+1)*(b+a))/2))