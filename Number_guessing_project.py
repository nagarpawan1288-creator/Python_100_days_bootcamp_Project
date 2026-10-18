
import random
logo = """
███╗   ██╗██╗   ██╗███╗   ███╗██████╗ ███████╗██████╗
████╗  ██║██║   ██║████╗ ████║██╔══██╗██╔════╝██╔══██╗
██╔██╗ ██║██║   ██║██╔████╔██║██████╔╝█████╗  ██████╔╝
██║╚██╗██║██║   ██║██║╚██╔╝██║██╔══██╗██╔══╝  ██╔══██╗
██║ ╚████║╚██████╔╝██║ ╚═╝ ██║██████╔╝███████╗██║  ██║
╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═╝

██████╗ ██╗   ██╗███████╗███████╗███████╗██╗███╗   ██╗ ██████╗
██╔════╝ ██║   ██║██╔════╝██╔════╝██╔════╝██║████╗  ██║██╔════╝
██║  ███╗██║   ██║█████╗  ███████╗███████╗██║██╔██╗ ██║██║  ███╗
██║   ██║██║   ██║██╔══╝  ╚════██║╚════██║██║██║╚██╗██║██║   ██║
╚██████╔╝╚██████╔╝███████╗███████║███████║██║██║ ╚████║╚██████╔╝
╚═════╝  ╚═════╝ ╚══════╝╚══════╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝
"""

print(logo)
print("Welcome to the Number Guessing Game")
print("I'm thinking of a number between 1 and 100")

computers = random.randint(1,101)

def compare(computer,user):      
    if user == computer:
        print(f"You got it! The answer was {computer}")
        return 0
    elif user > computer:
        print("It's high number")
        return -1
    elif user < computer:
        print("It's very low")
        return -1
    else:
        print("You entered invalid key")
    

def difficulty():
    try:
        level = input("Choose a difficulty. Type 'e' for easy or 'h' for hard\n")
    except ValueError:
        print("You entered invalid value")
    if level == 'e':
        return  10
    elif level == 'h':
        return  5
    else:
        print("You entered worng invalid key")
        



def game():
    points = difficulty()

    guess = 0

    while guess != computers:
        try:
            guess = int(input("Guess a number\n"))
        except ValueError:
            print("You enter invalid value")
        print(f"You have left {points} attempts")
        pk =compare(computer=computers,user=guess)
        points += pk
        if points == 0:
            print("You've run out of guesses, you lose.")
            break
           


game()
