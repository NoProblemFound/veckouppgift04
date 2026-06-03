import random

#1 Skapar ETT spelkort.
def new_card():
    suit = ["Klöver", "Hjärter", "Ruter", "Spader"]
    cards = [random.choice(suit), random.randint(2, 14)]
    return cards

#2 Jämför en lista med spelkort och identifiera om korten har samma valör.
def compare(cards):
    counts = []
    values = get_values(cards) #Siffror på korten.

    #Loopar genom alla kort
    #Om nuvarande kort har samma värde som föregående kort då ökar has_same_value med 1
    #Resultat läggs in i lista counts.
    #Sifforna i values är sorterad i stigande ordning.

    has_same_value = 1
    for i in range(1, len(values)):
        if values[i] == values[i - 1]:
            has_same_value += 1
        else:
            counts.append(has_same_value)
            has_same_value = 1 #"Justerar tillbaka denna variabel till 1
    counts.append(has_same_value)
    sorted_counts = sorted(counts, reverse=True) #Högst siffra står först

    if sorted_counts == [2, 1, 1, 1]:
        print("För uppgift 4-2: Du har fått par")

    return sorted_counts #För uppgifter efter 4-2

def get_values(cards):
    values = []
    #Plocka ut siffror till values.
    for card in cards:
        values.append(card[1]) #Valör finns i index 1 i listan
    sorted_values = sorted(values) #Sorterar och returnerar
    return sorted_values

#3
def poker_card(cards):
    values = get_values(cards) #Sifforna är sorterade i compare()
    counts = compare(cards)

    # Undersöker korten.
    if flush(cards) and values == [10, 11, 12, 13, 14]:
        return "Du har Royal straight flush!!!!!"
    elif flush(cards) and straight(values):
        return "Wow, du har Straight flush"
    elif flush(cards):
        return "Du har Färg"
    elif straight(values):
        return "Du har Stege"
    elif counts == [5]:
        return "Du har fått Femtal."
    elif counts == [4, 1]:
        return "Du har Fyrtal"
    elif counts == [3, 2]:
        return "Du har Kåk"
    elif counts == [3, 1, 1]:
        return "Du har Triss"
    elif counts == [2, 2, 1]:
        return "Du har Två par"
    elif counts == [2, 1, 1, 1]:
        return "Du har ett Par"
    else:
        return "Du har inget."

#Kontrollerar om korten har samma färg. Set() tar bort dubletter.
#Om längden av suit = 1 innebär det att korten innehåller bara 1 färg.
def flush(cards):
    suit =[]
    #Plocka ut färgerna.
    for card in cards:
        suit.append(card[0]) #Färgerna framgår i element 0 i listan
    #Kontrollera om det finns dubletter
    if len(set(suit))==1:
        return True #Endst en färg
    return False #Korten har flera färger


#Kontrollera om korten har 5 stigande nummer i serie.
#Skapar en lista av nummerserie som startar med värdet i value[0] och 5 efterföljande nummer.
#Värdet i values måste vara sorterat i stigande ordning.
def straight(values):
    length =  len(values)
    if values == list(range(values[0], values[0] + length)):
        return True
    return False


#Skapar 5 nya kort
def creat_5_cards():
    new_cards =[]
    for i in range(5):
        new_cards.append(new_card())
    return new_cards

#Snygga till utskriften av korten med en uppslagstabell/dictionary
def pretty_print_card(my_cards):
    my_dict ={
        2: "Två",
        3: "Tre",
        4: "Fyra",
        5: "Fem",
        6: "Sex",
        7: "Sju",
        8: "Åtta",
        9: "Nio",
        10: "Tio",
        11: "J",
        12: "Q",
        13: "K",
        14: "A"
    }
    for card in my_cards:
        print(card[0], my_dict[card[1]])
    print("")


#Testar new_card() funktion
print("\nTESTAR MED 2 KORT\n")
card1 = new_card()
card2 = new_card()
print(card1, card2)

#Testar compare() funktiom
my_cards = []
my_cards.append(card1)
my_cards.append(card2)
check_value = compare(my_cards)
print(check_value)

#Testar creat_5_cards()
print("\nTESTAR MED 5 KORT\n")
my_cards = creat_5_cards()
print(f"Du har fått följande kort:\n {my_cards}")
pretty_print_card(my_cards)

#Testar poker_card()
print(poker_card(my_cards))

