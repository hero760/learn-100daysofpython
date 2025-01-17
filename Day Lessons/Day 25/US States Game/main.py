import turtle
import pandas

### TODO Convert the guess to Title case
### TODO Check if the guess is among the 50 states
### TODO Write correct guesses onto the map
### TODO Use a loop to allow the user to keep guessing
### TODO Record the correct guesses in a list
### TODO Keep track of the score

score = 0
the_50_states = pandas.read_csv("50_states.csv")
series_states = the_50_states.state
correct_list_states = series_states.to_list()
answered_states = ()

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)


input_state = screen.textinput(title="Guess the State", prompt="What's another state's name?")
lowercase_answer_state = input_state.lower()
print(lowercase_answer_state)
def check_state():
    if lowercase_answer_state in correct_list_states:
        print(lowercase_answer_state)


turtle.mainloop()
