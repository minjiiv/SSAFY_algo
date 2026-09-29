# 6자리 숫자 입력
numbers = list(map(int, input().split()))


# i : 단계를 나타낼 파라미터
# path: 각 단계에서 고른 숫자 저장
# 지금까지 만든 순열의 상태를 나타낸다.
# used : 각 단계에서 사용한 인덱스 체크
def perm(i, path, used):

    # 기저조건
    if i == 6:
        # 순열을 완성한 상태
        # path에서 앞3/뒤3 앞 뒤가 각각 run 또는 triple 이면 baby-gin!

        a = sorted(path[:3])
        b = sorted(path[3:])

        if (a[0] == a[1] == a[2] or a[0] + 1 == a[1] and a[1] + 1 == a[2]) \
        and (b[0] == b[1] == b[2] or b[0] + 1 == b[1] and b[1] + 1 == b[2]):
            return True

        return False

    # 재귀호출
    for j in range(6):
        # j: 내가 i단계에서 고를 숫자의 인덱스
        # 이전에 j번 인덱스에 있는 숫자를 사용했는지 확인
        # 사용했다면 다른 인덱스에 있는 숫자를 사용하도록 건너뛴다.
        if used[j]:
            continue

        # j번 숫자 사용 체크
        # j번 숫자 순열에 넣고
        used[j] = 1
        path.append(numbers[j])

        if perm(i + 1, path, used):
            return True

        # j번 숫자 사용 해제
        # j번 숫자 순열에서 제거
        used[j] = 0
        path.pop()


# 0단계부터 시작, 순열 초기 상태(아무것도 선택 안함), 사용한 인덱스(아무것도 사용안함)
if perm(0, [], [0] * 6):
    print("Yes")
else:
    print("No")