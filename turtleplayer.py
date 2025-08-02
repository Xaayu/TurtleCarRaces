from turtle import Turtle 

playermove=20
FINISH_LINE_Y = 280
class player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.setheading(90)
        self.penup()
        self.goto(0,-500)
        
    def moving(self):
        self.forward(playermove)
            
            
    def Goto(self):
        self.goto(0,-500)
                        
            
    def is_at_finish_line(self):
        return self.ycor() > FINISH_LINE_Y
        