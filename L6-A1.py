import turtle

sc = turtle.Screen()
# creating a canvas
sc.bgcolor("lightblue")

sc.setup(500, 500)

turtle.title("welcome to turtle window")

#turtle object creation
board = turtle.Turtle()
board.fillcolor("red")

n = 4

for i in range(n):
    board.forward(100)
    board.left(360/n)

turtle.done()