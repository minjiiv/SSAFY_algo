T = int(input())

for tc in range(1,T+1):
    l, number = input().split()
    l=list(l)
    number=int(number)

    visited = [ [] for _ in range(number+1)]
    answer = 0

    def dfs(depth):
        global answer

        if depth == number:
            result = int(''.join(l))
            answer = max(answer,result)
            return

        state= ''.join(l)

        if state in visited[depth]:
            return

        visited[depth].append(state)

        for i in range(len(l) -1):
            for j in range(i+1, len(l)):

                l[i], l[j] = l[j], l[i]

                dfs(depth +1)

                l[i], l[j] = l[j], l[i]

    dfs(0)


    print(f"#{tc} {answer}")