N = int(input())

boxes = list(map(int, input().split()))

#지금까지 찾은 가장 큰 낙차
max_drop = 0

for i in range(N):
    drop = 0 # 떨어질 수 있는 칸 수

    # 현재 열의 오른쪽 열들 확인, i열 다음부터 확인
    for j in range(i+1, N):
        if boxes[i] > boxes[j]:
            drop += 1

    if drop > max_drop:
        max_drop = drop

print(max_drop)