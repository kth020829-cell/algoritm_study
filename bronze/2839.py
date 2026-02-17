N = int(input())

count = 0
while N >= 0:
    if N % 5 == 0:  # 5로 나누어 떨어지면
        count += N // 5
        print(count)
        break
    N -= 3           # 5로 안 나누어지면 3을 빼고 봉지 하나 추가
    count += 1
else:
    print(-1)        # 정확히 나눌 수 없을 때