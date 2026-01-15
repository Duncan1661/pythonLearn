from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("blue")
        self.score = 0
        self.penup()
        self.goto(0, 320)
        self.write(f"Score= {self.score}", align="center", font=("Arial", 20, "normal"))
        self.hideturtle()



    def increase(self):
        self.score+=1
        self.penup()
        self.goto(0,320)
        self.write(f"Score= {self.score}",align="center", font=("Arial",20, "normal"))
        self.hideturtle()

    def stop_screen(self):
        self.score += 0
        self.penup()
        self.goto(0, 0)
        self.write(f"GAME OVER!! Score= {self.score}", align="center", font=("Arial", 20, "normal"))
        self.hideturtle()


