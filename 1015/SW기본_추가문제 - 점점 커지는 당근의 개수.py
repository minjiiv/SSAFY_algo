T = int(input())

for tc in range(1,T+1):
    N = int(input())
    arr = list(map(int,input().split()))

    num = 1
    max_num =1

    for i in range(N-1):
        if arr[i] < arr[i+1]:
            num +=1
            if num > max_num:
                max_num = num
        else:
            num =1

    print(f"#{tc} {max_num}")