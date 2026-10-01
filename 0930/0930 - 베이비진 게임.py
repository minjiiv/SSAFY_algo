T = int(input())

for tc in range(1, T+1):
    card = list(map(int,input().split()))

    player_1 = [0] *10
    player_2 = [0] *10

    answer = 0

    for i in range(12):
        if i %2 ==0:
            player_1[card[i]] +=1


            # triplet 확인
            if player_1[card[i]] >=3:
                answer = 1
                break

            # run 확인
            for j in range(8):
                if player_1[j] >=1 and player_1[j+1] >=1 and player_1[j+2] >=1:
                    answer =1
                    break

        else:
            player_2[card[i]] +=1

            # triplet 확인
            if player_2[card[i]] >= 3:
                answer = 2
                break

            # run 확인
            for j in range(8):
                if player_2[j] >= 1 and player_2[j + 1] >= 1 and player_2[j + 2] >= 1:
                    answer = 2
                    break

        if answer != 0:
            break


    print(f"#{tc} {answer}")