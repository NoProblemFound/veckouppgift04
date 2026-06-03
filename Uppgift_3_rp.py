import random
#ver1
def increase():
    sum = 0
    i = 1
    while sum <22:
        sum += i
        i += 1
    print(f"Det första talet i talserien som överstiger 21 är {i}")

#ver2
def slump():
    sum = 0
    kort = []
    while sum <22:
        card = random.randint(1, 13)
        sum += card
        kort.append(card)
    print(kort)

#3
def blackjack():
    sum_player = 0
    sum_dealer = 0
    player = []
    dealer = []


    for i in range(2): #Delar ut 2 kort till spelare och dealer
        card_for_player = random.randint(1, 13)
        sum_player += card_for_player
        player.append(card_for_player)

        card_for_dealer = random.randint(1, 13)
        sum_dealer += card_for_dealer
        dealer.append(card_for_dealer)

    print(f"Dealer har {dealer} och fått ihop {sum_dealer} poäng")
    print(f"Dina kort är {player} och har {sum_player} poäng.")

    #Spelare får möjlighet att ta fler kort så länge ingen av summorna överstiger 21.
    while sum_player < 22 and sum_dealer <22:
        print("Vill du ha ett kort till (ja/nej)?")
        x =input()
        if x == "ja":
            card_for_player = random.randint(1, 13)
            sum_player += card_for_player
            player.append(card_for_player)
            print(f"Du har följande kort {player} och {sum_player} poäng")

            if sum_player > 21: #Spelaren har förlorat spelet
                break
        else:
            print(f"Du vill inte ha fler kort\n")
            break
    #Dealer tar fler kort
    while sum_dealer <= 17 and sum_dealer < sum_player and sum_player <=21:
        card_for_dealer = random.randint(1, 13)
        sum_dealer += card_for_dealer
        dealer.append(card_for_dealer)
        print(f"Dealer har följande kort {dealer} och {sum_dealer} poöng.")


    #Kontrollerar vem som har vunnit spelet
    if((sum_dealer >= sum_player or sum_player > 21) and sum_dealer < 22):
        print("Du har förlorat.")
    elif(sum_player >sum_dealer or sum_dealer >21):
        print("Du har vunnit.")









#    print(player)
#    print(dealer)
#    print(sum_player)
#    print(sum_dealer)


increase()
slump()
blackjack()