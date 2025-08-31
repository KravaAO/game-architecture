from settings import *

class Entity:
    def __init__(self, pos, size, entity_color=None):
        self.rect = Rect(*pos, *size)
        if entity_color:
            self.color = entity_color
        else:
            self.color = 'red'