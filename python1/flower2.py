import turtle

bob = turtle.Turtle()
bob.color("orange, red")
bob.speed("10")

bob.begin_fill()
for i in range(100):
    bob.right(-170)
    bob.forward(250)

bob.end_fill()

turtle.done()