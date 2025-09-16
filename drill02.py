from pico2d import *
import math as m
open_canvas(800,600)
grass = load_image('grass.png')
character = load_image('character.png')
start=(20,90)
square=(760,470)
x = start[0]+square[0]*0.5
y= start[1]
t=square[0]*0.5
while True:
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    t = t + 5
    if t<square[0]:
        x = x + 5
    elif t < square[0]+square[1]:
        y = y + 5
    elif t < square[0]*2+square[1]:
        x = x - 5
    elif t < square[0]*2+square[1]*2:
        y = y - 5
    elif t < square[0]*2.5+square[1]*2:
        x = x + 5
    elif t < square[0]*2.5+square[1]*2+1200:
        y = (start[1]+square[1]*0.5)-(square[1]/2)*m.cos((t-(square[0]*2.5+square[1]*2))*math.pi/600)
        x = (start[0]+square[0]*0.5)-(square[1]/2)*m.sin((t-(square[0]*2.5+square[1]*2))*math.pi/600)
    else:
        x = start[0] + square[0] * 0.5
        y = start[1]
        t = square[0] * 0.5
    delay(0.01)
close_canvas()

