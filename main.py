from turtle import *
from random import randint

tdez = Turtle()
tdez.speed(1000)
tdez.penup()

tdez.goto(-300, 200)
tdez.color("green")
tdez.write("Turtle race", font=("verdana", 48, "bold"))

xx = 200
yy = 325
box_size = 45

colors = ["black", "white"]

for row in range(15):
    for col in range(3):
        tdez.goto(xx + col * box_size, yy - row * box_size)
        tdez.pendown()
        tdez.fillcolor(colors[(row + col) % 2])
        tdez.begin_fill()
        for i in range(4):
            tdez.forward(box_size)
            tdez.right(90)
        tdez.end_fill()
        tdez.penup()

t = Turtle()
t.color("gray")
t.shape("circle")
t.speed(100)
t.penup()
t.goto(-200, -20)

t1 = Turtle()
t1.color("black")
t1.shape("circle")
t1.speed(100)
t1.penup()
t1.goto(-200, 20)

finish = 200

while t.xcor() < finish and t1.xcor() < finish:
    t.forward(randint(1, 10))
    t1.forward(randint(1, 10))

    if t1.xcor() > finish:
        tdez.goto(-300, 0)
        tdez.color("green")
        tdez.write("Winner: P1", font=("verdana", 48, "bold"))
    elif t.xcor() > finish:
        tdez.goto(-300, 0)
        tdez.color("green")
        tdez.write("Winner: P2", font=("verdana", 48, "bold"))
    else:
        pass

mainloop()