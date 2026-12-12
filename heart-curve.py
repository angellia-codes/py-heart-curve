import math
import random
import turtle

def draw_heart():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.title("Heart Curve")
    screen.setup(500, 500)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()
    pen.pensize(2)

    colors = ["red", "blue", "lime", "yellow", "orange", "magenta", "cyan", "pink"]

    for i in range(120):
        angle = i * (2 * math.pi / 120)

        x = 16 * math.sin(angle) ** 3
        y = 13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle)

        pen.penup()
        pen.goto(x * 12, y * 12)
        pen.color(random.choice(colors))
        pen.pendown()
        pen.dot(6)

    screen.mainloop()

if __name__ == "__main__":
    draw_heart()