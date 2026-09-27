T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))

    # 선택 정렬
    for i in range(N - 1):
        max_idx = i

        for j in range(i + 1, N):
            if arr[j] > arr[max_idx]:
                max_idx = j

        arr[i], arr[max_idx] = arr[max_idx], arr[i]

    result = []

    right = N - 1
    left = 0

    for i in range(10):
        if i % 2 == 0:
            result.append(arr[right])
            right += 1
        else:
            result.append(arr[left])
            left -= 1

    print(f"#{tc}", *result)