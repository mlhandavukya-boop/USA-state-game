import turtle
import pandas

screen = turtle.Screen()
t = turtle.Turtle()
t.hideturtle()
t.penup()

screen.title("U.S. state game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

states = pandas.read_csv("50_states.csv")   # load ONCE
list_of_states = states.state.to_list()

correct_state = []
game_on = True

while game_on:
    score = len(correct_state)
    answer = screen.textinput(
        title=f"{score}/50 of correct states",
        prompt="Another state name?"
    )

    if answer is None:
        break

    answer = answer.title()

    if answer in list_of_states and answer not in correct_state:
        correct_state.append(answer)

        x = states.loc[states["state"] == answer, "x"].iloc[0]
        y = states.loc[states["state"] == answer, "y"].iloc[0]

        t.goto(int(x), int(y))
        t.write(answer, font=("Arial", 7, "normal"))
