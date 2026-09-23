T = int(input())

di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]

count =0

for tc in range(1, T + 1):
    N, M = map(int, input().split())

    arr = [list(map(int, input().split())) for _ in range(N)]

    for i in range(N):
        for j in range(M):
            if arr[i][j] == "L":
                count +=1

