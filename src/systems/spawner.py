import pygame
import random
import math
from src.entities.enemy import Enemy
from src.settings import *


class EnemySpawner:
    def __init__(self):
        self.timer = 0.0
        self.interval = ENEMY_SPAWN_INTERVAL
        self.count = ENEMY_SPAWN_COUNT_BASE
        self.enemy_hp = ENEMY_HP_BASE
        self.enemy_speed = ENEMY_SPEED_BASE

        self.difficulty_timer = 0.0

    def update(self, dt: float, player_world_x: float, player_world_y: float, enemy_group: pygame.sprite.Group):
        self.timer += dt
        self.difficulty_timer += dt

        # Scale difficulty over time
        if self.difficulty_timer >= DIFFICULTY_INTERVAL:
            self.difficulty_timer = 0.0
            self.enemy_speed *= ENEMY_SPEED_SCALE
            self.enemy_hp = int(self.enemy_hp * ENEMY_HP_SCALE)
            self.count = max(1, int(self.count * ENEMY_SPAWN_SCALE))
            self.interval = max(0.3, self.interval * 0.95)

        if self.timer >= self.interval:
            self.timer = 0.0
            self._spawn_wave(player_world_x, player_world_y, enemy_group)

    def _spawn_wave(self, px: float, py: float, group: pygame.sprite.Group):
        for _ in range(self.count):
            angle = random.uniform(0, math.tau)
            dist = random.uniform(SPAWN_MARGIN + SCREEN_WIDTH // 2,
                                  SPAWN_MARGIN + SCREEN_WIDTH // 2 + 80)
            x = px + math.cos(angle) * dist
            y = py + math.sin(angle) * dist
            enemy = Enemy(x, y, hp=self.enemy_hp, speed=self.enemy_speed)
            group.add(enemy)
