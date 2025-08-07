
# main.py
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from coin import Coin
from textures import load_texture
from config import WIN_WIDTH, WIN_HEIGHT

def init_gl():
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_TEXTURE_2D)
    glClearColor(0.1, 0.1, 0.1, 1)

def main():
    pygame.init()
    pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("3D Coin Toss")

    init_gl()
    gluPerspective(45, (WIN_WIDTH / WIN_HEIGHT), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)

    try:
        tails_tex = load_texture("assets/2Tail.jpg")
        heads_tex = load_texture("assets/1Head.jpg")
        
    except Exception as e:
        print(f"Texture loading failed: {e}")
        pygame.quit()
        return

    coin = Coin(heads_tex, tails_tex)

    clock = pygame.time.Clock()
    running = True

    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN and event.key == K_SPACE:
                coin.spinning = True

        coin.update()
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        coin.draw()
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
