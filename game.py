import pygame
import sys
from player import Player

class Game:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        screen_height = 400
        screen_width = 400
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption('Ilya')
        self.moving_sprites = pygame.sprite.Group()
        self.player = Player(130, 120)
        self.moving_sprites.add(self.player)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    self.player.attack()
            self.moving_sprites.update()
            self.screen.fill((0, 0, 0))
            self.moving_sprites.draw(self.screen)
            pygame.display.flip()
            self.clock.tick(60)



