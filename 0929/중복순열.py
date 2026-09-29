path = []

# x: 단계, 이 문제에서는 숫자를 고른 횟수

def KFC(x):

    # 기저조건  (숫자 3개 고르면 끝)
    if x==3: #level
        print(path)
        return

    for i in range(1,7): #branch
        path.append(i)
        KFC(x+1)
        path.pop()

KFC(0)