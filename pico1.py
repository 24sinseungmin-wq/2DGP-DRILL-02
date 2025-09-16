from pico2d import *
import math as m
open_canvas(800,600)
grass = load_image('grass.png')
character = load_image('character.png')
x = 400
y=100
t=300
while True:
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    if t<600:
        x = x + 5
    elif t < 1000:
        y = y + 5
    elif t < 1600:
        x = x - 5
    elif t < 2000:
        y = y - 5
    elif t < 2300:
        x = x + 5
    elif t< 3300:
        y = 300-200*m.cos((t-2300)/(50*math.pi))
        x = 400+200*m.sin((t-2300)/(50*math.pi))
    else:
        x=400
        y=100
        t=300
    t = t + 5
    delay(0.01)
close_canvas()

