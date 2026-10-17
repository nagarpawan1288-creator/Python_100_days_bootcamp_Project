import random
logo = """
██████╗ ██╗      █████╗  ██████╗██╗  ██╗     ██╗ █████╗  ██████╗██╗  ██╗
██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝     ██║██╔══██╗██╔════╝██║ ██╔╝
██████╔╝██║     ███████║██║     █████╔╝      ██║███████║██║     █████╔╝
██╔══██╗██║     ██╔══██║██║     ██╔═██╗ ██   ██║██╔══██║██║     ██╔═██╗
██████╔╝███████╗██║  ██║╚██████╗██║  ██╗╚█████╔╝██║  ██║╚██████╗██║  ██╗
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚════╝ ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝
"""
logo2 = """
.------.  .------.  .------.  .------.  .------.
|A_  _ |  |10_ _ |  |J /\  |  |Q /\  |  |K /\  |
|( \/ )|  |( \/ )|  | /\/\ |  | \  / |  | /\/\ |
| \  / |  | \  / |  | \  / |  |  \/  |  | \  / |
|  \/ A|  |  \/10|  |  \/ J|  |  \/ Q|  |  \/ K|
`------'  `------'  `------'  `------'  `------'
"""


def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card


def calculate_score(cards):
    if 11 in cards and 10 in cards and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(user,computer):
    if user== computer:
        return "Draw"
    elif user == 0 :
        return "Win with a Blackjack"
    elif computer == 0:
        return "Lose, opponent has blackjack"
    elif user > 21:
        return "You went over, you lose"
    elif computer > 21:
        return "Opponent went over. You win"
    elif computer < user:
        return "You win"
    else:
        return "You lose"
def play():
    print(logo)
    print(logo2)
    user_card = []
    computer_card = []
    computer_score = -1
    user_score = -1

    is_game_over = False


    for x in range(2):
        computer_card.append(deal_card())
        user_card.append(deal_card())



    while not is_game_over:
        user_score = calculate_score(user_card)
        computer_score= calculate_score(computer_card)
        print(f"Your cards: {user_card}, current_score: {user_score}")
        print(f"Computer's first card: {computer_card[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_want_deal = input("Type 'y' to get another card, type 'n' to pass\n")
            if user_want_deal == 'y':
                user_card.append(deal_card())
            else:
                is_game_over = True

        
    while computer_score != 0 and computer_score < 17:
        computer_card.append(deal_card())
        computer_score = calculate_score(computer_card)



    print(f"Your final hand: {user_card}, final score: {user_score}")
    print(f"Computer's final hand {computer_card}, final score: {computer_score}")
    print(compare(user=user_score,computer=computer_score))


while input("Do you want to play a game of Blackjack? Type 'y' or 'n':\n") == "y":
    print("\n"*20)
    play()




