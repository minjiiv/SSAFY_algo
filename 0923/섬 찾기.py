T = int(input())

di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]



for tc in range(1, T + 1):
    count = 0
    N, M = map(int, input().split())

    arr = [list(input()) for _ in range(N)]

    for i in range(N):
        for j in range(M):
            if arr[i][j] == "L":
                count +=1

                stack = [(i, j)]
                arr[i][j] = "W"

                while stack:
                    x, y = stack.pop()

                    for d in range(4):
                        nx = x + di[d]
                        ny = y + dj[d]

                        if 0 <= nx < N and 0 <= ny < M:
                            if arr[nx][ny] == "L":
                                arr[nx][ny] = "W"
                                stack.append((nx, ny))

    print(f"#{tc} {count}")

