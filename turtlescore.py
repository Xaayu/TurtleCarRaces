from turtle import *

FONT = ("Arial", 24, "normal")  # ✅ Defined FONT properly

class turtlescores(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1  # ✅ Start from Level 1
        self.penup()
        self.hideturtle()
        self.goto(-500, 600)
        self.update_score()  # ✅ Just show level without increasing

    def update_score(self):
        self.clear()
        self.write(f"Level: {self.level}", align="left", font=FONT)  # ✅ Use valid font

    def increase_l(self):        
        self.level += 1
        self.update_score()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=FONT)