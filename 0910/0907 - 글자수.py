T = int(input())

for tc in range(1, T+1):
    str1=input()
    str2=input()

    count = {}

    #str1에 있는 문자들 저장
    for ch in str1:
        if ch not in count:
            count[ch] =0


    #str2 돌면서 str1에 있는 문자 count
    for ch in str2:
        if ch in count:
            count[ch] +=1

    #가장 많이 나온 문자의 개수
    answer = 0
    for ch in count:
        if count[ch] > answer:
            answer = count[ch]


    print(f"#{tc} {answer}")