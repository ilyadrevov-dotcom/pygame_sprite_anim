import pygame
from physics import PhysicsObject
class Player(PhysicsObject):
    def __init__(self, pos, *args):
        super().__init__(*args)

        self.sprites = [pygame.image.load(f'src/enemy/attack/enemy_attack_{i}.png') for i in range(7)]
        self.current_sprite = 0.0
        self.animation_speed = 0.2
        self.image = self.sprites[int(self.current_sprite)]
        self.rect = self.image.get_rect(center=pos)
        self.is_animating = False
        self.is_attacking = False
        self.direction = 0


