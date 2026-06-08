import pygame
import math
from src.settings import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float, hp: int, speed: float):
        super().__init__()
        self.image = pygame.Surface((ENEMY_SIZE * 2, ENEMY_SIZE * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, RED, (ENEMY_SIZE, ENEMY_SIZE), ENEMY_SIZE)
        self.rect = self.image.get_rect(center=(x, y))

        self.world_x = float(x)
        self.world_y = float(y)

        self.hp = hp
        self.max_hp = hp
        self.speed = speed
        self.damage = ENEMY_DAMAGE

    def update(self, dt: float, player_world_x: float, player_world_y: float, camera_offset: pygame.Vector2):
        # Move toward player
        dx = player_world_x - self.world_x
        dy = player_world_y - self.world_y
        dist = math.hypot(dx, dy)
        if dist > 0:
            self.world_x += (dx / dist) * self.speed * dt
            self.world_y += (dy / dist) * self.speed * dt

        self.rect.centerx = int(self.world_x - camera_offset.x)
        self.rect.centery = int(self.world_y - camera_offset.y)

    def take_damage(self, amount: int) -> bool:
        """Returns True if the enemy dies."""
        self.hp -= amount
        return self.hp <= 0

    def draw_health_bar(self, surface: pygame.Surface):
        ratio = self.hp / self.max_hp
        bar_w = ENEMY_SIZE * 2
        bar_h = 3
        x = self.rect.left
        y = self.rect.top - 5
        pygame.draw.rect(surface, (80, 0, 0), (x, y, bar_w, bar_h))
        pygame.draw.rect(surface, RED, (x, y, int(bar_w * ratio), bar_h))
