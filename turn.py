from create_game import shuffle_deck


BLACKJACK = 21
DEALER_LIMIT = 17
class fff:
    def __init__()
        

def play_turn():
    print("\n===== Blackjack =====")
    deck = shuffle_deck()
    player_hand = [deck.pop(), deck.pop()]
    player_score = calculate_value(player_hand)
    computer_hand = [deck.pop(), deck.pop()]
    computer_score =calculate_value(computer_hand)
    print(f"Your hand: {print_cards(player_hand)} | Total: {player_score}")
    print(f"Computer's hand: {computer_hand[0][0]}, ?")  
    if check_black_jack(player_hand):   
        print("Black Jack! You win!")
        return
    elif check_black_jack(computer_hand): 
        print(f"Computer hand: {print_cards(computer_hand)} | Total: {computer_score}")
        print("Black Jack! Computer win!")
        return
    else:
        player_score = player_turn(player_hand, deck)
        if player_score is None:
            return
        computer_score = computer_turn(computer_hand, deck)
        if computer_score is None:
            return
        print(f"Final score: You {player_score} | Computer {computer_score}")
        print(f"{check_winner(computer_score, player_score)} win!")
 
        
def player_turn(player_hand, deck):
    """Returns the player's final score, or None if the player busts."""
    while True:
        move = input("Draw or stand? [d/s]: ").strip().lower()
        if move == "d":
            card = deck.pop()
            player_hand.append(card)
            score = calculate_value(player_hand)
            print(f"You drew: {card[0]}")
            print(f"Your hand: {print_cards(player_hand)} | Total: {score}")
            if score > 21:
                print("Bust!")
                print("You lose!")
                return None
            if score == 21:
                return score
        elif move == "s":
            return calculate_value(player_hand)
        else:
            print("Wrong option, try again!")


def computer_turn(computer_hand, deck):
    """Returns the computer's final score, or None if the computer busts."""
    score = calculate_value(computer_hand)
    print(f"Computer hand: {print_cards(computer_hand)} | Total: {score}")
    while score < 17:
        card = deck.pop()
        computer_hand.append(card)
        score = calculate_value(computer_hand)
        print(f"Computer drew: {card[0]}")
        print(f"Computer hand: {print_cards(computer_hand)} | Total: {score}")
        if score > 21:
            print("Bust!")
            print("You win!")
            return None
    return score 


def sum_hand(hand):
    total = 0
    for h in hand:
        total += h[1]
    return total
     
    
def calculate_value(hand):
    if ("A", 1) in hand and sum_hand(hand) + 10 <= BLACKJACK:
        return sum_hand(hand) + 10
    return sum_hand(hand)
 
         
def check_black_jack(hand):
        return calculate_value(hand) == BLACKJACK


def check_winner(computer_score, player_score):
    if computer_score > player_score:
        return "Computer"
    elif computer_score < player_score:
        return "You"
    else:
        return "No one"
    

def print_cards(cards):
    return ", ".join(card[0] for card in cards)
    
    
if __name__ == "__main__":
    play_turn()
    