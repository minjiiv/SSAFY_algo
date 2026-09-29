path = []
used = [0] * 3
numbers = [5,6,7]



# x: 단계, 이 문제에서는 숫자를 고른 횟수
def KFC(x):

    # 기저조건  (숫자 3개 고르면 끝)
    if x==3: #level
        print(path)
        return

    for i in range(3): #branch
        # i번 인덱스 숫자를 이전에 사용했다면
        if used[i]:
            # 다른 숫자로
            continue

        #i번 인덱스 숫자를 사용한다고 체크
        used[i]=1
        path.append(numbers[i])
        KFC(x+1)
        used[i]=0
        path.pop()

KFC(0)
