from random import randint


def create_deck():
    pictures = ["J", "Q", "K", "A"]
    deck = []
    for i in range(2, 11):
        deck.append((str(i), i))
        if i == 10:
            for p in pictures:
                if p != "A":
                    deck.append((p, i))
                else:
                    deck.append((p, i - 9))
    return deck*4


def shuffle_deck():
    deck = create_deck()
    for t in range(10000):
        first_index = randint(0,len(deck) - 1)
        second_index = randint(0,len(deck) - 1)
        while second_index == first_index:
           second_index = randint(0,len(deck) - 1)  
        deck[first_index], deck[second_index] = deck[second_index], deck[first_index]
    return deck

    
def