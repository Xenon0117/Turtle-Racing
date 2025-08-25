from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self):
        self.all_cars=[]

    def create_car(self):
        random_chance=random.randint(1,6)
        if random_chance==6:
            new_car=Turtle(shape='square')
            new_car.color(random.choice(COLORS))
            new_car.shapesize(stretch_len=2,stretch_wid=1)
            new_car.penup()
            x_pos=290
            y_pos=random.randint(-250,250)
            new_car.goto(x=x_pos,y=y_pos)
            self.all_cars.append(new_car)

    def move_car(self):
        for car in self.all_cars:
            car.bk(STARTING_MOVE_DISTANCE)