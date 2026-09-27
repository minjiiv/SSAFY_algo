T = int(input())

for tc in range(1, T+1):
    N=int(input())

    tri = []

    for i in range(N):
        row = []
        for j in range(i+1):
            if j==0 or j==i:
                row.append(1)
            else:
                total = tri[i-1][j-1] + tri[i-1][j]
                row.append(total)
        tri.append(row)


    print(f"#{tc}")

    for row in tri: #tri에서 row 한 줄씩 꺼냄
        line = ""
        for k in range(len(row)):
            if k ==0:
                line += str(row[k]) #row[k]는 숫자, str로 바꾼 후 line에 붙임
            else:
                line = line + " " + str(row[k])
        print(line)




