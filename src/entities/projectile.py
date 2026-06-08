import pygame
import math
from src.settings import *


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float, target_x: float, target_y: float):
        super().__init__()
        self.image = pygame.Surface((BULLET_SIZE * 2, BULLET_SIZE * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, YELLOW, (BULLET_SIZE, BULLET_SIZE), BULLET_SIZE)
        self.rect = self.image.get_rect(center=(x, y))

        self.world_x = float(x)
        self.world_y = float(y)
        self.damage = BULLET_DAMAGE

        dx = target_x - x
        dy = target_y - y
        dist = math.hypot(dx, dy)
        if dist > 0:
            self.vx = (dx / dist) * BULLET_SPEED
            self.vy = (dy / dist) * BULLET_SPEED
        else:
            self.vx = BULLET_SPEED
            self.vy = 0

        # Kill after travelling this far (world units)
        self.max_range = 600.0
        self.travelled = 0.0

    def update(self, dt: float, camera_offset: pygame.Vector2):
        step_x = self.vx * dt
        step_y = self.vy * dt
        self.world_x += step_x
        self.world_y += step_y
        self.travelled += math.hypot(step_x, step_y)

        self.rect.centerx = int(self.world_x - camera_offset.x)
        self.rect.centery = int(self.world_y - camera_offset.y)

        if self.travelled >= self.max_range:
            self.kill()


class XPOrb(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float):
        super().__init__()
        self.image = pygame.Surface((XP_ORB_SIZE * 2, XP_ORB_SIZE * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 220, 220), (XP_ORB_SIZE, XP_ORB_SIZE), XP_ORB_SIZE)
        self.rect = self.image.get_rect(center=(x, y))
        self.world_x = float(x)
        self.world_y = float(y)
        self.value = XP_ORB_VALUE

    def update(self, dt: float, camera_offset: pygame.Vector2):
        self.rect.centerx = int(self.world_x - camera_offset.x)
        self.rect.centery = int(self.world_y - camera_offset.y)
