L = []
su = 0
for i in range(5):
    g = int(input())
    if g < 40:
        g = 40
    L.append(g)
    su += g
print(int(su/5))