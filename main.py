import turtle

# Set up the screen
turtle.Screen().bgcolor("purple")
turtle.setup(400, 300)
turtle.title("polygon on a canvas")

# Create turtle object
board = turtle.Turtle()

# Number of sides
n = 4
angle = 360 / n

# Draw the polygon
for i in range(n):
    board.forward(100)
    board.right(angle)

# Finish
turtle.done()