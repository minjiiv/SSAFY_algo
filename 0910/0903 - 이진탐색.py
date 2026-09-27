def count(P, target):
    l, r = 1, P
    steps = 0

    while True:
        c = (l + r)//2
        steps +=1
        if c == target:
            return steps
        elif c < target:

        else:
            r = c -1

T = int(input())
for tc in range(1, T+1):
    P, A ,B= map(int, input().split())

    count_a = count(P,A)
    count_b = count(P,B)

    if count_a < count_b:
        winner = "A"
    elif count_b < count_a:
        winner = "B"
    else:
        winner = "0"

    print(f"#{tc} {winner}")