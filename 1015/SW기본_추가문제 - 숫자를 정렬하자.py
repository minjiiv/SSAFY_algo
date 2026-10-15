T = int(input())

for tc in range(1,T+1):
    N = int(input())
    lst = list(map(int,input().split()))

    for i in range(N-1):
        min_idx = i

        for j in range(i+1,N):
            if lst[min_idx] > lst[j]:
                min_idx = j

        lst[min_idx], lst[i] = lst[i], lst[min_idx]


    print(f"#{tc}", *lst)
