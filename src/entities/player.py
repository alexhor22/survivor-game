import pygame
import math
from src.settings import *


class Player(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float):
        super().__init__()
        self.image = pygame.Surface((PLAYER_SIZE * 2, PLAYER_SIZE * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, GREEN, (PLAYER_SIZE, PLAYER_SIZE), PLAYER_SIZE)
        self.rect = self.image.get_rect(center=(x, y))

        # World position (floats for sub-pixel movement)
        self.world_x = float(x)
        self.world_y = float(y)

        self.hp = PLAYER_MAX_HP
        self.max_hp = PLAYER_MAX_HP
        self.speed = PLAYER_SPEED
        self.alive = True

        self.xp = 0
        self.level = 1
        self.xp_to_next = XP_PER_LEVEL

        # Invincibility frames after taking damage
        self.invincible_timer = 0.0
        self.invincible_duration = 0.8  # seconds

    def update(self, dt: float, camera_offset: pygame.Vector2):
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
        dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])

        # Normalize diagonal movement
        if dx != 0 and dy != 0:
            dx *= 0.7071
            dy *= 0.7071

        self.world_x += dx * self.speed * dt
        self.world_y += dy * self.speed * dt

        # Update screen position
        self.rect.centerx = int(self.world_x - camera_offset.x)
        self.rect.centery = int(self.world_y - camera_offset.y)

        # Tick invincibility
        if self.invincible_timer > 0:
            self.invincible_timer -= dt

    def take_damage(self, amount: int):
        if self.invincible_timer > 0:
            return
        self.hp -= amount
        self.invincible_timer = self.invincible_duration
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def gain_xp(self, amount: int):
        self.xp += amount
        while self.xp >= self.xp_to_next:
            self.xp -= self.xp_to_next
            self.level_up()

    def level_up(self):
        self.level += 1
        self.xp_to_next = int(XP_PER_LEVEL * (self.level ** 1.2))
        # Fully heal on level-up (classic bullet heaven feel)
        self.hp = self.max_hp

    def draw_hud(self, surface: pygame.Surface):
        """Draw HP bar and XP bar directly on the HUD surface."""
        bar_w = 200
        bar_h = 14

        # HP bar (top-left)
        hp_ratio = self.hp / self.max_hp
        pygame.draw.rect(surface, (80, 0, 0), (10, 10, bar_w, bar_h))
        pygame.draw.rect(surface, RED, (10, 10, int(bar_w * hp_ratio), bar_h))
        pygame.draw.rect(surface, WHITE, (10, 10, bar_w, bar_h), 1)

        # XP bar (below HP)
        xp_ratio = self.xp / self.xp_to_next
        pygame.draw.rect(surface, (0, 50, 80), (10, 28, bar_w, bar_h))
        pygame.draw.rect(surface, BLUE, (10, 28, int(bar_w * xp_ratio), bar_h))
        pygame.draw.rect(surface, WHITE, (10, 28, bar_w, bar_h), 1)
