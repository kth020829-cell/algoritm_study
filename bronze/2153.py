import string
import math

L = list(string.ascii_letters)
a = input()
c = 0

for i in a:
    c += L.index(i) + 1  # 내부 루프 없이 바로 더함

for i in range(2, int(math.sqrt(c)) + 1):
    if c % i == 0:
        print('It is not a prime word.')
        break
else:
    print('It is a prime word.')