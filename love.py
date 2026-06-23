import turtle
import math
import time

# Setup layar
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Love Animation")

# Setup turtle
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pencolor("red")
t.pensize(2)

# Manual update biar animasi halus
screen.tracer(0)

# Membuat love dari kecil ke besar
for scale in range(1, 50):

    first = True
    t.penup()

    for deg in range(361):

        rad = math.radians(deg)

        x = 16 * (math.sin(rad) ** 3)
        y = (
            13 * math.cos(rad)
            - 5 * math.cos(2 * rad)
            - 2 * math.cos(3 * rad)
            - math.cos(4 * rad)
        )

        # ukuran love
        x *= scale * 1.5
        y *= scale * 1.5

        if first:
            t.goto(x, y)
            t.pendown()
            first = False
        else:
            t.goto(x, y)

        # update saat sedang menggambar
        if deg % 2 == 0:
            screen.update()
            time.sleep(0.001)

turtle.done()