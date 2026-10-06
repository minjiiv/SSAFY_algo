T = int(input())

for tc in range(1, T + 1):
    N, M = map(int, input().split())
    num = list(map(int, input().split()))

    # 1. make_set
    p = [0] * (N + 1)

    for i in range(1, N + 1):
        p[i] = i

    # 2. find_set
    def find_set(x):
        if p[x] == x:
            return x

        p[x] = find_set(p[x])
        return p[x]

    # 3. union
    def union(x, y):
        king_x = find_set(x)
        king_y = find_set(y)

        if king_x != king_y:
            p[king_y] = king_x

    # 4. M개의 신청 처리
    for i in range(0, 2 * M, 2):
        a = num[i]
        b = num[i + 1]

        union(a, b)

    # 5. 그룹 개수 세기
    count = 0

    for i in range(1, N + 1):
        if find_set(i) == i:
            count += 1

    print(f"#{tc} {count}")