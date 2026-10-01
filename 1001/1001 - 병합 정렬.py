count = 0

def merge_sort(m):
    if len(m) ==1:
        return m

    mid = len(m)//2

    left = m[:mid]
    right = m[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)


def merge(left, right):
    global count

    if left[-1] > right[-1]:
        count +=1

    li= ri = 0

    result = []

    while li <len(left) or ri <len(right):
        if li < len(left) and ri < len(right):
            if left[li]<= right[ri]:
                result.append(left[li])
                li +=1

            else:
                result.append(right[ri])
                ri +=1

        elif li < len(left):
            result.append(left[li])
            li+=1

        elif ri < len(right):
            result.append(right[ri])
            ri +=1
    return result



T = int(input())

for tc in range(1,T+1):
    N = int(input())
    L = list(map(int, input().split()))

    count = 0 # tc마다 count 초기화

    L = merge_sort(L)

    print(f"#{tc} {L[N//2]} {count}")


