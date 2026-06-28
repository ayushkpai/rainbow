import random
import turtle as t

def get_line_length():
    choice = input("Enter line length (long, medium, short): ")
    if choice == "long":
        return 250
    elif choice == "medium":
        return 200
    else:
        return 100

def get_line_width():
    choice = input("Enter line width (superthick, thick, thin): ")
    if choice == "superthick":
        return 40
    elif choice == "thick":
        return 25
    else:
        return 10

def inside_window():
    left_limit = (-t.window_width() / 2) + 100
    right_limit = (t.window_width() / 2) - 100
    top_limit = (t.window_height() / 2) - 100
    bottom_limit = (-t.window_height() / 2) + 100

    x, y = t.pos()
    return left_limit < x < right_limit and bottom_limit < y < top_limit

def move_turtle(line_length):
    pen_colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    t.pencolor(random.choice(pen_colors))

    if inside_window():
        angle = random.randint(0, 180)
        t.right(angle)
        t.forward(line_length)
    else:
        t.backward(line_length)

line_length = get_line_length()
line_width = get_line_width()

t.title("Rainbow")
t.shape("turtle")
t.fillcolor("green")
t.bgcolor("black")
t.speed("fastest")
t.pensize(line_width)

while True:
    move_turtle(line_length)