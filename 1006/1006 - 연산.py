T = int(input())

for tc in range(1, T + 1):
    N, M = map(int, input().split())

    # 숫자를 인덱스로 사용해서 방문 여부와 연산 횟수 저장
    visited = [0] * 1000001

    # BFS 큐
    q = [N]
    front = 0

    # 시작 위치
    visited[N] = 1

    while q:
        i = q[front]
        front += 1

        # 목표 숫자에 도착하면 종료
        if i == M:
            break

        # 현재 숫자에서 할 수 있는 4가지 연산
        for next_i in [i + 1, i - 1, i * 2, i - 10]:

            # 자연수이면서 100만 이하이고, 아직 방문하지 않았다면
            if 1 <= next_i <= 1000000 and visited[next_i] == 0:

                # 현재 횟수 + 1
                visited[next_i] = visited[i] + 1

                # 다음 탐색을 위해 큐에 추가
                q.append(next_i)

    # 시작을 1로 기록했으므로 실제 연산 횟수는 -1
    print(f"#{tc} {visited[M] - 1}")