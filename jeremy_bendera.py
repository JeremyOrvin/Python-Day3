import turtle

screen = turtle.Screen()
screen.title("Bendera Merah Putih - Indonesia")
screen.setup(width=800, height=600)

bendera = turtle.Turtle()
bendera.speed(3)
bendera.penup()

def gambar_persegi_panjang(warna, lebar, tinggi, x, y):
    bendera.goto(x, y)
    bendera.pendown()

    bendera.color("black", warna) 
    bendera.begin_fill()
    for _ in range(2):
        bendera.forward(lebar)
        bendera.right(90)
        bendera.forward(tinggi)
        bendera.right(90)
    bendera.end_fill()
    bendera.penup()

bendera.pensize(2) 
gambar_persegi_panjang("red", 400, 100, -200, 100)

gambar_persegi_panjang("green", 400, 100, -200, 0)

bendera.goto(-200, 100)
bendera.pendown()
bendera.color("brown")
bendera.pensize(10)

bendera.setheading(270) 
bendera.forward(400)

bendera.hideturtle()
turtle.done()
