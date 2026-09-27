T = int(input())

for tc in range(1,T+1):
    N,K = map(int, input().split())
    A = [1,2,3,4,5,6,7,8,9,10,11,12] #1부터 12까지의 숫자를 가진 집합

    # 부분집합의 개수
    count = 0

    # 모든 부분집합 확인 (<<비트연산자)
    for i in range(1 << len(A)):
        cnt = 0 #부분집합 안에 들어있는 원소 개수
        total = 0 #부분집합 안에 들어있는 원소들의 합

        for j in range(len(A)):
            if i & (1 << j):
                total += A[j]

        if cnt == N and total ==K:
            count += 1

    print(f"#{tc} {count}")



