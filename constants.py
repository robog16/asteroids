# Šírka a výška herného okna.
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# Nastavenia hráča: polomer, rýchlosť otáčania, pohybu a strieľania.
PLAYER_RADIUS = 20
PLAYER_TURN_SPEED = 300
PLAYER_SPEED = 200
PLAYER_SHOOT_SPEED = 500
PLAYER_SHOOT_COOLDOWN = 0.3

# Polomer strely, ktorá sa vystrelí z hráča.
SHOT_RADIUS = 5

# Nastavenia asteroidov: minimálny polomer, počet typov a frekvencia spawningu.
ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE = 0.8  # sekundy
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS