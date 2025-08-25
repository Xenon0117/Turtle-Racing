import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

player=Player()

level=Scoreboard()
car=CarManager()
screen = Screen()
screen.bgcolor('black')
screen.setup(width=600, height=600)
screen.title('Turtle Race')
screen.tracer(0)
screen.listen()
screen.onkey(fun=player.move,key='w')
game_is_on = True
speed=0.3
while game_is_on: 
    time.sleep(speed)
    screen.update()
    car.create_car()
    # for _ in range(6):
    car.move_car()
    for cars in car.all_cars:
        if player.distance(cars)<20:
            game_is_on=level.game_over()
    if player.ycor()>280:
        level.increase_score()
        player.reset()
        print(speed)
        speed-=0.05 if speed>0.05 else speed==0.05
#     # car.create_car()
    

screen.exitonclick()
