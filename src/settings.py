# Game settings

# Window
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
TITLE = "Survivor Game"
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (220, 50, 50)
GREEN = (50, 200, 50)
BLUE = (50, 100, 220)
YELLOW = (255, 220, 0)

# Player
PLAYER_SPEED = 180          # pixels per second
PLAYER_MAX_HP = 100
PLAYER_SIZE = 20            # radius in pixels

# Enemies
ENEMY_SPEED_BASE = 60       # pixels per second
ENEMY_HP_BASE = 30
ENEMY_DAMAGE = 10
ENEMY_SIZE = 14
ENEMY_SPAWN_INTERVAL = 1.5  # seconds between spawns
ENEMY_SPAWN_COUNT_BASE = 2  # enemies per spawn event
SPAWN_MARGIN = 60           # how far off-screen enemies spawn

# XP Orbs
XP_ORB_SIZE = 6
XP_ORB_VALUE = 10
XP_PER_LEVEL = 100          # XP needed per level (scales up)

# Projectiles
BULLET_SPEED = 400
BULLET_DAMAGE = 20
BULLET_SIZE = 5
BULLET_COOLDOWN = 0.4       # seconds between auto-fire

# Difficulty scaling (applied every 30 seconds)
DIFFICULTY_INTERVAL = 30    # seconds
ENEMY_SPEED_SCALE = 1.05
ENEMY_HP_SCALE = 1.10
ENEMY_SPAWN_SCALE = 1.15
