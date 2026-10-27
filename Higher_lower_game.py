import random


data = [
    {
        "name": "Cristiano Ronaldo",
        "profession": "Footballer",
        "place": "Portugal",
        "followers": 650
    },
    {
        "name": "Lionel Messi",
        "profession": "Footballer",
        "place": "Argentina",
        "followers": 505
    },
    {
        "name": "Selena Gomez",
        "profession": "Singer",
        "place": "United States",
        "followers": 430
    },
    {
        "name": "Dwayne Johnson",
        "profession": "Actor",
        "place": "United States",
        "followers": 395
    },
    {
        "name": "Kylie Jenner",
        "profession": "Businesswoman",
        "place": "United States",
        "followers": 400
    },
    {
        "name": "Virat Kohli",
        "profession": "Cricketer",
        "place": "India",
        "followers": 272
    },
    {
        "name": "Taylor Swift",
        "profession": "Singer",
        "place": "United States",
        "followers": 285
    },
    {
        "name": "Justin Bieber",
        "profession": "Singer",
        "place": "Canada",
        "followers": 295
    },
    {
        "name": "Narendra Modi",
        "profession": "Politician",
        "place": "India",
        "followers": 105
    },
    {
        "name": "Shah Rukh Khan",
        "profession": "Actor",
        "place": "India",
        "followers": 48
    },
    {
        "name": "Priyanka Chopra",
        "profession": "Actress",
        "place": "India",
        "followers": 92
    },
    {
        "name": "Ariana Grande",
        "profession": "Singer",
        "place": "United States",
        "followers": 380
    },
    {
        "name": "Kim Kardashian",
        "profession": "Media Personality",
        "place": "United States",
        "followers": 365
    },
    {
        "name": "Zendaya",
        "profession": "Actress",
        "place": "United States",
        "followers": 185
    },
    {
        "name": "Bill Gates",
        "profession": "Entrepreneur",
        "place": "United States",
        "followers": 10
    },
    {
        "name": "Elon Musk",
        "profession": "Entrepreneur",
        "place": "United States",
        "followers": 220
    },
    {
        "name": "MrBeast",
        "profession": "YouTuber",
        "place": "United States",
        "followers": 350
    },
    {
        "name": "PewDiePie",
        "profession": "YouTuber",
        "place": "Sweden",
        "followers": 110
    },
    {
        "name": "BTS",
        "profession": "Music Band",
        "place": "South Korea",
        "followers": 80
    },
    {
        "name": "Emma Watson",
        "profession": "Actress",
        "place": "United Kingdom",
        "followers": 75
    }
]

logo =  r'''
 _   _ _       _               
| | | (_)     | |              
| |_| |_  __ _| |__   ___ _ __ 
|  _  | |/ _` | '_ \ / _ \ '__|
| | | | | (_| | | | |  __/ |   
\_| |_/_|\__, |_| |_|\___|_|   
           __/ |               
          |___/                
 _                        
| |                       
| |     _____      _____ _ __
| |    / _ \ \ /\ / / _ \ '__|
| |___| (_) \ V  V /  __/ |
\_____/\___/ \_/\_/ \___|_|
'''

def account_data(account):
   account_name = account["name"]
   account_desc = account["profession"]
   account_place = account["place"]
   return f"{account_name}, a {account_desc}, from {account_place}"


def check_correct(first, second, guess):
    if first > second:
        return guess == "a"
    elif second > first:
        return guess == "b"
    else:
        return False

score = 0
should_play = True

b = random.choice(data)
while should_play:
    a = b
    b = random.choice(data)
    if a == b:
        a = random.choice(data)

    print(logo)

    print(f"Compare A: {account_data(a)}")
    print("""
     _    __    
    | |  / /____
    | | / / ___/
    | |/ (__  ) 
    |___/____(_)""")
    print(f"Against B: {account_data(b)}")
    try:
       user = input("Who has more followers? Type 'A' or 'B':\n").lower()
    except ValueError:
        print("You entered invalid key. try again")
        user = input("Who has more followers? Type 'A' or 'B':\n").lower()
    print("\n"*20)

    follower_1 = a["followers"]
    followers_2 = b["followers"]





    is_correct = check_correct(first=follower_1,second=followers_2,guess=user)



    if is_correct:
       score+=1
       print(f"You are right! current score is {score}")
    else:
       print(logo)
       print(f"Sorry, that's wrong! You final score is {score}")
       should_play = False