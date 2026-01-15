from turtle import Turtle

class Wall(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.goto(350,290)
        self.pendown()
        self.back(700)
        self.hideturtle()
