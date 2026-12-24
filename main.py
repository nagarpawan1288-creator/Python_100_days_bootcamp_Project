import pandas as pd
from turtle import Turtle,Screen

#Open csv file
with open("50_states.csv") as f:
    df = pd.read_csv(f)

#Create screen
screen = Screen()
screen.title("U.S Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle = Turtle()
turtle.shape(image)

all_state = df.state.to_list()
guess_state = []

while len(guess_state) < len(all_state):
    answer_state = screen.textinput(title=f"{len(guess_state)}/50 states correct",prompt="What's the another state's name").title()
    if answer_state == "Exit":
        break


    #find missing states and creating a csv file
    missing_state = []
    for x in all_state:
        if x not in guess_state:
            missing_state.append(x)

    new_file = pd.DataFrame(missing_state)
    new_file.to_csv("Missing_states.csv")

    #Finding actual guess state and write state name correct place on map
    if answer_state in all_state:
        guess_state.append(answer_state)
        t = Turtle()
        t.hideturtle()
        t.penup()
        dj = df[df.state==answer_state]
        t.goto(x=dj.x.item(),y=dj.y.item())
        t.write(dj.state.item())

screen.exitonclick()