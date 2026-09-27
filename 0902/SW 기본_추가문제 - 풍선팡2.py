T = int(input())

# 상하좌우
di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]

for tc in range(1, T + 1):
    N, M = map(int, input().split())

    arr = [list(map(int, input().split())) for _ in range(N)]

    answer = 0

    # 모든 배열의 풍선 하나씩 선택
    for i in range(N):
        for j in range(M):
            cnt = arr[i][j] #선택된 풍선의 꽃가루 개수


            #상하좌우 풍선 확인
            for k in range(4):
                ni = i + di[k]
                nj = j + dj[k]

                if 0 <= ni < N and 0 <= nj < M:
                    cnt += arr[ni][nj]

            if cnt > answer:
                answer = cnt

    print(f"#{tc} {answer}")