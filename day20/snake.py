from turtle import *
STARTING_POSITIONS = [(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE = 20
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()

    def create_snake(self):
        for position in STARTING_POSITIONS:
            new_segment = Turtle("square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(position)
            self.segments.append(new_segment)

    def add_body(self):
        newer_x = self.segments[-1].xcor()
        newer_y = self.segments[-1].ycor()

        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(newer_x,newer_y)
        self.segments.append(new_segment)






    def move_snake(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[seg_num-1].xcor()
            new_y = self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(new_x,new_y)
        self.segments[0].forward(MOVE_DISTANCE)


    def move_up(self):
        if self.segments[0].heading() != 270:  # not moving down
            self.segments[0].setheading(90)

    def move_down(self):
        if self.segments[0].heading() != 90:   # not moving up
            self.segments[0].setheading(270)

    def move_left(self):
        if self.segments[0].heading() != 0:    # not moving right
            self.segments[0].setheading(180)

    def move_right(self):
        if self.segments[0].heading() != 180:  # not moving left
            self.segments[0].setheading(0)

