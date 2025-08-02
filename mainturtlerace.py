from turtle import*
from turtleplayer import player
from turtlecars import turtleCar
from turtle import time
from turtle import Screen
from turtlescore import turtlescores


p=player()
c=turtleCar()
s=Screen()
s.tracer(0)
l=turtlescores()



game_on=True
             
def on_screen_tap(x, y):
    p.moving()
    

s.onscreenclick(on_screen_tap)
while game_on:
    time.sleep(0.1)
    s.update()
    c.create_c()
    c.move_cars()
    
    for C in c.c_list:
        if C.distance(p) < 20:
            l.game_over()
            game_on =False
 
    if p.is_at_finish_line():
        p.Goto()
        c.increase_speed()
        l.increase_l()
  
    

s.exitonclick()