T =int(input())

for tc in range(1, T+1):
    N = int(input())
    numbers = input()
    M = int(input())
    answer = input()

    j = 0

    for i in range(N):
        if numbers[i] == answer[j]:
            j +=1

            if j == M:
                break

    if j == M:
        ans = 1
    else:
        ans = 0

    print(f"#{tc} {ans}")





