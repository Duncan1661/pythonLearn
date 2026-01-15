from turtle import *
from snake import Snake
import time
from food import Food
from scoreboard import Scoreboard
from wall import Wall


screen = Screen()
screen.setup(width=650, height=700)
screen.bgcolor("black")
screen.title("snake game")
screen.listen()

screen._root.attributes('-topmost',True)

screen.tracer(0)
snake = Snake()
food = Food()
scoreboard = Scoreboard()
wall = Wall()




game_on = True

while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move_snake()


    if snake.segments[0].distance(food) < 15:
        food.refresh()
        scoreboard.clear()
        scoreboard.increase()
        snake.add_body()

    if snake.segments[0].xcor()>=320 or snake.segments[0].xcor()<=-330 or snake.segments[0].ycor()>=300 or snake.segments[0].ycor()<=-345:
        scoreboard.clear()
        scoreboard.stop_screen()
        game_on= False
    for i in range(int(len(snake.segments)) - 2):
        if snake.segments[0].distance(snake.segments[i + 1]) < 5:
            scoreboard.stop_screen()
            game_on = False










    screen.onkey(snake.move_up, "Up")
    screen.onkey(snake.move_down, "Down")
    screen.onkey(snake.move_left, "Left")
    screen.onkey(snake.move_right, "Right")














screen.exitonclick()