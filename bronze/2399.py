n = int(input())
arr = sorted(map(int, input().split()))

total = 0
prefix_sum = 0

for i in range(n):
    total += arr[i] * i - prefix_sum
    prefix_sum += arr[i]

print(total * 2)  # 양쪽 쌍 (i,j)와 (j,i) 모두 포함