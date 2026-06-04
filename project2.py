'''
Drew Lincoln
I created a landscape with grass, three buildings, a sun, a cloud, and a tree.
'''

import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    segment_length = length / segments
    original_heading = t.heading()

    for i in range(segments):
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)

    t.setheading(original_heading)

    if fill_color:
        t.end_fill()

def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()


# YOU MUST add function calls in this draw_scene function definition
# Chat GPT used to help with drawing buildings on top of grass
def draw_scene(t):
    """Landscape with buildings standing on top of the grass"""

    screen = t.getscreen()
    screen.bgcolor("skyblue")

    # --- GROUND ---
    t.setheading(0)
    jump_to(t, -400, -100)
    draw_rectangle(t, 800, 200, "green")

    # --- SUN ---
    t.setheading(0)
    jump_to(t, 200, 200)
    draw_circle(t, 50, "yellow")

    # --- CLOUD ---
    t.setheading(0)
    jump_to(t, -100, 250)
    draw_circle(t, 25, "white")

    t.setheading(0)
    jump_to(t, -60, 250)
    draw_circle(t, 25, "white")

    # --- BUILDING 1 ---
    # start at bottom-right corner, face left so rectangle goes up
    t.setheading(180)
    jump_to(t, -200, -100)
    draw_rectangle(t, 100, 200, "gray")

    # windows
    t.setheading(180)
    jump_to(t, -230, -50)
    draw_square(t, 20, "white")

    t.setheading(180)
    jump_to(t, -270, -50)
    draw_square(t, 20, "white")

    # --- BUILDING 2 ---
    t.setheading(180)
    jump_to(t, 0, -100)
    draw_rectangle(t, 100, 200, "blue")

    # --- BUILDING 3 ---
    t.setheading(180)
    jump_to(t, 200, -100)
    draw_rectangle(t, 100, 180, "red")

    # --- TREE TRUNK ---
    t.setheading(180)
    jump_to(t, 320, -100)
    draw_rectangle(t, 20, 100, "brown")

    # --- TREE TOP ---
    t.setheading(0)
    jump_to(t, 310, 0)
    draw_circle(t, 40, "green")


# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()

# if this script is executed, call the main() function
if __name__ == "__main__":
    main()