import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField


# Hlavná funkcia, ktorá spúšťa celú hru a riadi herný loop.
def main():
    # Inicializácia knižnice Pygame a vytvorenie hlavného okna hry.
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Vytvorenie skupín objektov, ktoré sa budú aktualizovať a vykresľovať.
    # Skupina updatable obsahuje objekty, ktoré majú byť aktualizované každým tickom.
    updatable = pygame.sprite.Group()
    # Skupina drawable obsahuje objekty, ktoré sa majú vykresľovať na obrazovku.
    drawable = pygame.sprite.Group()
    # Samostatná skupina asteroidov pre jednoduchú kontrolu kolízií.
    asteroids = pygame.sprite.Group()
    # Samostatná skupina striel, aby sme vedeli, ktoré projektily sú aktívne.
    shot_group = pygame.sprite.Group()

    # Priradenie kontajnerov jednotlivým triedam, aby sa objekty automaticky pridávali do správnych skupín.
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shot_group, updatable, drawable)

    # Vytvorenie poľa asteroidov, ktoré bude počas hry generovať nové objekty.
    asteroid_field = AsteroidField()

    # Priradenie kontajnerov pre hráča.
    Player.containers = (updatable, drawable)

    # Vytvorenie hráča na začiatku hry v strede obrazovky.
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Premenná pre časový rozdiel medzi rámcami, aby pohyb bol plynulý.
    dt = 0

    # Hlavná herná slučka, ktorá beží neustále, kým hra neskončí.
    while True:
        # Spracovanie udalostí, napríklad zatvorenie okna alebo stlačenie klávesov.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Aktualizácia všetkých objektov, ktoré majú byť poháňané herným tickom.
        updatable.update(dt)

        # Kontrola, či hráč narazil do nejakého asteroidu.
        for aster in asteroids:
            if aster.collides_with(player):
                print("Game over!")
                sys.exit()

        # Kontrola, či strela zasiahla asteroid.
        for aster in asteroids:
            for sht in shot_group:
                if sht.collides_with(aster):
                    sht.kill()
                    aster.split()

        # Vymazanie obrazovky pred každým novým rámcom.
        screen.fill("black")

        # Vykreslenie všetkých objektov, ktoré majú byť viditeľné na obrazovke.
        for obj in drawable:
            obj.draw(screen)

        # Zobrazenie aktuálneho rámca na obrazovke.
        pygame.display.flip()

        # Obmedzenie frekvencie snímkov na 60 FPS, aby hra nebola príliš rýchla.
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()