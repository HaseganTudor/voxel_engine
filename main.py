import pygame as pg


from OpenGL.GL import *

SCREEN_SIZE = (800, 600)
SCREEN_COLOR = (0.1,0.1,0.1,1.0)
WINDOW_CREATION_FLAGS = pg.OPENGL | pg.DOUBLEBUF
FRAMERATE = 60

pg.init()

screen = pg.display.set_mode(SCREEN_SIZE, WINDOW_CREATION_FLAGS)
clock  = pg.time.Clock()
glClearColor(*SCREEN_COLOR)

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            exit()

    glClear(GL_COLOR_BUFFER_BIT )
    clock.tick(FRAMERATE)
    pg.display.flip()
