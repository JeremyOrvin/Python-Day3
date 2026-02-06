import turtle
import random

layar = turtle.Screen()
layar.bgcolor("black")
layar.title("Star Art - Python Turtle")

star = turtle.Turtle()
star.speed(5)
star.pensize(2)

warna = ["red", "yellow", "blue", "green", "white", "purple", "orange"]

def gambar_bintang(ukuran):
    star.penup()
    star.goto(-ukuran/2, 20)
    star.pendown()
    
    star.begin_fill()
    for i in range(5):
        star.color(random.choice(warna))
        star.forward(ukuran)
        star.right(144)
    star.end_fill()

gambar_bintang(200)

star.penup()
star.goto(0, -150)
star.color("white")
star.write("Bintang Ajaib", align="center", font=("Verdana", 20, "bold"))

star.hideturtle()
turtle.done()
