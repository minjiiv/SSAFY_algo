T = int(input())

for tc in range(1, T+1):
    N = int(input())
    carrot = list(map(int, input().split()))

    count = 1
    max_count = 1

    for i in range(N-1):
        if carrot[i+1] > carrot[i]:
            count += 1
            if count > max_count:
                max_count = count
        else:
            count = 1

    print(f"#{tc} {max_count}")