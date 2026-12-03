from turtle import Turtle, Screen
import pandas

data = pandas.read_csv("50_states.csv")

turtle = Turtle()
writer = Turtle()
writer.penup()
writer.hideturtle()
screen = Screen()
screen.title("U.S. State Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
the_game = 1
guessed_states = []
while the_game<50:
    missing_states = []
    answer = screen.textinput(title=f"[{the_game}/50] of the states correct", prompt="Enter a state :").title()
    states_list = data ["state"].to_list()
    for state in states_list:
        if state not in guessed_states:
            missing_states.append(state)
    df = pandas.DataFrame(missing_states)
    df.to_csv("states_to_learn.csv")
    if answer == "Exit":
        break
    if answer in states_list:
        guessed_states.append(answer)
        the_game += 1
        my_state = data[data["state"] == answer]
        x_cord = my_state["x"].item()
        y_cord = my_state["y"].item()
        writer.goto(x_cord, y_cord)
        writer.write(f"{my_state['state'].item()}" ,align="center", font=("Arial", 8, "normal"))


