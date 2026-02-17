import sys
input = sys.stdin.readline

K, L = map(int, input().split())
log = {}

for i in range(L):
    student = input().strip()
    log[student] = i  # 마지막 신청 순서로 갱신

# 마지막 신청 기준으로 정렬
result = sorted(log.items(), key=lambda x: x[1])

for i in range(min(K, len(result))):
    print(result[i][0])