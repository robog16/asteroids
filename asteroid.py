import pygame
from circleshape import CircleShape
from constants import *
import random


# Trieda reprezentujúca asteroid, ktorý sa pohybuje po obrazovke a môže sa rozbiť na menšie časti.
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        # Vytvorenie asteroidu so zadanou pozíciou a polomerom.
        super().__init__(x, y, radius)

    # Vykreslí asteroid ako obrys kruhu na obrazovku.
    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)

    # Aktualizuje pozíciu asteroidu podľa jeho aktuálnej rýchlosti.
    def update(self, dt):
        self.position += (self.velocity * dt)

    # Rozdelí asteroid na dve menšie časti po zásahu strelu.
    def split(self):
        # Odstránenie pôvodného asteroidu z hry.
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            # Náhodne zvolí uhol rozdelenia a vytvorí dve nové rýchlejšie časti.
            random_angle = random.uniform(20, 50)
            vector_1 = self.velocity.rotate(random_angle)
            vector_2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            new_aster1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_aster2 = Asteroid(self.position.x, self.position.y, new_radius)

            new_aster1.velocity = vector_1 * 1.2
            new_aster2.velocity = vector_2 * 1.2

        