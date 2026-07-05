import pygame
from constants import *
from circleshape import CircleShape


# Trieda reprezentujúca strelu, ktorú vystrelí hráč.
class Shot(CircleShape):
    def __init__(self, x, y):
        # Vytvorenie strely s danou pozíciou a polomerom.
        super().__init__(x, y, SHOT_RADIUS)

    # Vykreslí strelu ako malý biely kruh na obrazovke.
    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)

    # Aktualizuje pozíciu strely podľa jej rýchlosti.
    def update(self, dt):
        self.position += (self.velocity * dt)

