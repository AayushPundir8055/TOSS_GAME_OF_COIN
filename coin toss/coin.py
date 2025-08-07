# coin.py
from OpenGL.GL import *
from OpenGL.GLU import *
from math import pi, sin, cos
from config import COIN_RADIUS, COIN_THICKNESS
import random

class Coin:
    def __init__(self, heads_tex, tails_tex):
        self.heads_tex = heads_tex
        self.tails_tex = tails_tex
        self.spinning = False
        self.angle = 0
        self.result = "heads"  # Default side

    def draw(self):
        glPushMatrix()
        glRotatef(self.angle, 1, 0, 0)
        if self.result == "heads":
            glBindTexture(GL_TEXTURE_2D, self.heads_tex)
        else:
            glBindTexture(GL_TEXTURE_2D, self.tails_tex)
        self.draw_faces()
        glPopMatrix()

    def draw_faces(self):
        slices = 64

        # Draw only the result face
        if self.result == "heads":
            glBindTexture(GL_TEXTURE_2D, self.heads_tex)
            z = COIN_THICKNESS/2
        else:
            glBindTexture(GL_TEXTURE_2D, self.tails_tex)
            z = -COIN_THICKNESS/2

        glBegin(GL_TRIANGLE_FAN)
        glTexCoord2f(0.5, 0.5)
        glVertex3f(0.0, 0.0, z)
        for i in range(slices+1):
            theta = 2.0 * pi * i / slices
            x = COIN_RADIUS * cos(theta)
            y = COIN_RADIUS * sin(theta)
            glTexCoord2f(0.5 + 0.5 * cos(theta), 0.5 + 0.5 * sin(theta))
            glVertex3f(x, y, z)
        glEnd()

        # Draw side
        glBindTexture(GL_TEXTURE_2D, 0)
        glColor3f(0.8, 0.8, 0.8)
        glBegin(GL_QUAD_STRIP)
        for i in range(slices+1):
            theta = 2.0 * pi * i / slices
            x = COIN_RADIUS * cos(theta)
            y = COIN_RADIUS * sin(theta)
            glVertex3f(x, y, COIN_THICKNESS/2)
            glVertex3f(x, y, -COIN_THICKNESS/2)
        glEnd()

    def update(self):
        if self.spinning:
            self.angle += 10
            if self.angle >= 360 * 5:  # After 5 spins
                self.spinning = False
                self.angle = 0
                self.result = random.choice(["heads", "tails"])  # Randomize result                self.result = random.choice(["heads", "tails"])  # Randomize result
