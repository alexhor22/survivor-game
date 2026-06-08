import pygame
import math
from src.entities.projectile import Projectile
from src.settings import *


class AutoWeapon:
    """Fires at the nearest enemy automatically."""

    def __init__(self):
        self.cooldown = BULLET_COOLDOWN
        self.timer = 0.0

    def update(self, dt: float, player_world_x: float, player_world_y: float,
               enemies: pygame.sprite.Group, projectiles: pygame.sprite.Group):
        self.timer += dt
        if self.timer < self.cooldown:
            return

        # Find nearest enemy
        nearest = None
        nearest_dist = float("inf")
        for enemy in enemies:
            dist = math.hypot(enemy.world_x - player_world_x, enemy.world_y - player_world_y)
            if dist < nearest_dist:
                nearest_dist = dist
                nearest = enemy

        if nearest is None:
            return

        self.timer = 0.0
        p = Projectile(
            player_world_x,
            player_world_y,
            nearest.world_x,
            nearest.world_y,
        )
        projectiles.add(p)
