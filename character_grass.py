from pico2d import *
open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')
for y in range(-15,15):
    grass.draw_now(400, 30-y)
for y in range(-5,5):
    character.draw_now(400-y, 90-y)

delay(5)
close_canvas()
