T = int(input())

for tc in range(1, T+1):
    N, K = map(int,input().split())
    lst = list(map(int,input().split()))

    pos = 0

    while pos < N-1:
        next_pos = pos

        for i in range(pos+1, min(pos + K +1, N)):
            if lst[i] == 1:
                next_pos = i

        if next_pos == pos:
            pos = min(pos+K, N-1)
            break
        else:
            pos = next_pos

    print(f"#{tc} {pos+1}")




