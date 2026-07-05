import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *


# Trieda reprezentujúca hráča, ktorý sa môže pohybovať, otočiť a strieľať.
class Player(CircleShape):
    def __init__(self, x, y):
        # Vytvorenie hráča ako objektu s kruhovým tvarom a zadaným polomerom.
        super().__init__(x, y, PLAYER_RADIUS)
        # Uhol natočenia hráča, ktorý sa mení podľa vstupu od používateľa.
        self.rotation = 0
        # Časovač, ktorý zabraňuje príliš rýchlemu strieľaniu.
        self.timer = 0

    # Vytvorí body trojuholníka, ktorý predstavuje vzhľad hráča v hre.
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    # Vykreslí hráča na obrazovku ako obrys trojuholníka.
    def draw(self, screen):
        pygame.draw.polygon(screen, 'white', self.triangle(), 2)

    # Otočí hráča o určitý uhol v závislosti od rýchlosti hry.
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    # Presunie hráča dopredu alebo dozadu podľa jeho orientácie.
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    # Vystrelí strelu, ak je splnený cooldown medzi výstrelmi.
    def shoot(self):
        if self.timer > 0:
            return None

        # Vytvorenie novej strely na pozícii hráča.
        new_shot = Shot(self.position.x, self.position.y)
        # Nastavenie počiatočnej rýchlosti strely v smere, ktorým je hráč natočený.
        new_shot.velocity = pygame.Vector2(0, 1)
        new_shot.velocity = new_shot.velocity.rotate(self.rotation)
        new_shot.velocity *= PLAYER_SHOOT_SPEED
        # Nastavenie cooldownu pre ďalší výstrel.
        self.timer = PLAYER_SHOOT_COOLDOWN

    # Spracuje vstup z klávesnice a aktualizuje stav hráča.
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rotate(-dt)
        if keys[pygame.K_RIGHT]:
            self.rotate(dt)
        if keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_DOWN]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        # Zníženie časovača po každom ticku, aby sa opäť dalo strieľať.
        self.timer -= dt
        