from turtle import*
import random
c_color=["red","blue","green","grey","orange","pink"]

c_move=10
c_increment =4


class turtleCar(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.c_list=[]
        self.speed_c=c_move
        
    def create_c(self):
        if random.randint(1,3)==1:
            new_car=Turtle("square")                   
            new_car.shapesize(1,2)
            new_car.color(random.choice(c_color))
            new_car.penup()
            random_y = random.randint(-400, 400)
            new_car.goto(400, random_y)
            self.c_list.append(new_car)
        
    def move_cars(self):
        for turtleCar in self.c_list:
            turtleCar.backward(self.speed_c)
        
              
    def increase_speed(self):
        self.speed_c += c_increment