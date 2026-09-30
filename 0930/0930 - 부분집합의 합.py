T = int(input())

for tc in range(1,T+1):
    N, K = map(int,input().split())

    answer = 0

    for i in range(1 <<12):
        count = 0
        total = 0

        for j in range(12):
            if i &(1<<j):
                count +=1
                total += j+1

        if count == N and total ==K:
            answer +=1


    print(f"#{tc} {answer}")

