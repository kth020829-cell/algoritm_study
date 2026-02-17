n = int(input())
books = {}

for _ in range(n):
    title = input().strip()
    books[title] = books.get(title, 0) + 1

# 가장 많이 팔린 수
max_sold = max(books.values())

# 판매량이 최댓값인 책들 중 사전순으로 가장 앞선 책
bestseller = min([title for title, cnt in books.items() if cnt == max_sold])

print(bestseller)