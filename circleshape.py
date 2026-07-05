import pygame


# Základná trieda pre všetky herné objekty, ktoré majú kruhový tvar.
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # Pridanie objektu do skupín, ak sú predefinované kontajnery.
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    # Metóda na vykreslenie objektu, ktorú musia prepísať konkrétne triedy.
    def draw(self, screen):
        pass

    # Metóda na aktualizáciu objektu, ktorú musia prepísať konkrétne triedy.
    def update(self, dt):
        pass

    # Kontroluje kolíziu medzi dvoma objektami podľa vzdialenosti ich centier.
    def collides_with(self, other):
        distance = self.position.distance_to(other.position)
        if distance <= self.radius + other.radius:
            return True
        else:
            return False


