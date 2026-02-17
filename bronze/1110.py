a = input() # 12
c = 0
if len(a) == 1:
    a = '0'+a # 12
a = int(a) #12
x = a # 12

while True:
    c+=1
    x = (x%10)*10 + ((x//10)+(x%10))%10 # 23
    if x == a:
        break
print(c)
