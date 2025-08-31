from settings import *
from core.entity import Entity

class Player(Entity):
    speed = 5

    def update(self):
        draw.rect(window, self.color, self.rect)

    def move(self):
        keys = key.get_pressed()
        if keys[K_s]: self.rect.y += self.speed
