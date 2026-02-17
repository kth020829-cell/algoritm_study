a = int(input())
b = input()

l = []

for i in b:
    l.append(i)

print(a*int(l[-1]))
print(a*int(l[1]))
print(a*int(l[0]))
print(a*int(b))