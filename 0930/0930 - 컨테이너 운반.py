T = int(input())

for tc in range(1, T + 1):
    N, M = map(int, input().split())
    w_list = list(map(int, input().split()))
    t_list = list(map(int, input().split()))

    answer = 0

    # 화물은 무거운 것부터, 트럭은 큰 것부터 정렬하고 맞춰보기
    w_list.sort(reverse=True)
    t_list.sort(reverse=True)

    for truck in t_list:
        for i in range(len(w_list)):
            if w_list[i] <= truck:
                answer += w_list[i]
                w_list.pop(i)
                break

    print(f"#{tc} {answer}")
