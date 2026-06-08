import pygame
import sys

from src.settings import *
from src.entities.player import Player
from src.entities.projectile import Projectile, XPOrb
from src.systems.spawner import EnemySpawner
from src.systems.weapon import AutoWeapon


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 28)
        self.big_font = pygame.font.SysFont(None, 64)

        self.state = "playing"  # "playing" | "game_over"
        self._init_game()

    def _init_game(self):
        self.player = Player(0, 0)
        self.camera = pygame.Vector2(0, 0)

        self.enemies = pygame.sprite.Group()
        self.projectiles = pygame.sprite.Group()
        self.xp_orbs = pygame.sprite.Group()

        self.spawner = EnemySpawner()
        self.weapon = AutoWeapon()

        self.elapsed = 0.0

    # ------------------------------------------------------------------
    # Main loop
    # ------------------------------------------------------------------
    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            self._handle_events()

            if self.state == "playing":
                self._update(dt)
                self._draw()
            elif self.state == "game_over":
                self._draw_game_over()

    # ------------------------------------------------------------------
    # Events
    # ------------------------------------------------------------------
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if self.state == "game_over" and event.key == pygame.K_r:
                    self.state = "playing"
                    self._init_game()

    # ------------------------------------------------------------------
    # Update
    # ------------------------------------------------------------------
    def _update(self, dt: float):
        self.elapsed += dt

        # Camera follows player
        self.camera.x = self.player.world_x - SCREEN_WIDTH // 2
        self.camera.y = self.player.world_y - SCREEN_HEIGHT // 2

        # Update player
        self.player.update(dt, self.camera)

        # Spawn enemies
        self.spawner.update(dt, self.player.world_x, self.player.world_y, self.enemies)

        # Auto-fire weapon
        self.weapon.update(dt, self.player.world_x, self.player.world_y, self.enemies, self.projectiles)

        # Update projectiles
        for p in list(self.projectiles):
            p.update(dt, self.camera)

        # Update enemies
        for e in list(self.enemies):
            e.update(dt, self.player.world_x, self.player.world_y, self.camera)

        # Update XP orbs
        for orb in list(self.xp_orbs):
            orb.update(dt, self.camera)

        # --- Collisions ---
        self._handle_collisions()

        if not self.player.alive:
            self.state = "game_over"

    def _handle_collisions(self):
        # Projectiles vs enemies
        hits = pygame.sprite.groupcollide(self.enemies, self.projectiles, False, True,
                                          collided=pygame.sprite.collide_circle_ratio(0.8))
        for enemy, bullets in hits.items():
            for bullet in bullets:
                dead = enemy.take_damage(bullet.damage)
                if dead:
                    orb = XPOrb(enemy.world_x, enemy.world_y)
                    self.xp_orbs.add(orb)
                    enemy.kill()

        # Enemies vs player
        for enemy in self.enemies:
            dx = enemy.world_x - self.player.world_x
            dy = enemy.world_y - self.player.world_y
            if (dx * dx + dy * dy) < ((PLAYER_SIZE + ENEMY_SIZE) ** 2):
                self.player.take_damage(enemy.damage)

        # XP orbs vs player (generous pickup radius)
        pickup_radius = PLAYER_SIZE * 3
        for orb in list(self.xp_orbs):
            dx = orb.world_x - self.player.world_x
            dy = orb.world_y - self.player.world_y
            if (dx * dx + dy * dy) < (pickup_radius ** 2):
                self.player.gain_xp(orb.value)
                orb.kill()

    # ------------------------------------------------------------------
    # Draw
    # ------------------------------------------------------------------
    def _draw(self):
        self.screen.fill(BLACK)

        # Draw grid (visual reference for movement)
        self._draw_grid()

        # Draw sprites
        self.xp_orbs.draw(self.screen)
        for enemy in self.enemies:
            self.screen.blit(enemy.image, enemy.rect)
            enemy.draw_health_bar(self.screen)
        self.projectiles.draw(self.screen)
        self.screen.blit(self.player.image, self.player.rect)

        # HUD
        self.player.draw_hud(self.screen)
        self._draw_stats()

        pygame.display.flip()

    def _draw_grid(self):
        grid_size = 80
        col = (25, 25, 35)
        # Offset grid by camera so it tiles infinitely
        ox = int(self.camera.x) % grid_size
        oy = int(self.camera.y) % grid_size
        for x in range(-grid_size, SCREEN_WIDTH + grid_size, grid_size):
            pygame.draw.line(self.screen, col, (x - ox, 0), (x - ox, SCREEN_HEIGHT))
        for y in range(-grid_size, SCREEN_HEIGHT + grid_size, grid_size):
            pygame.draw.line(self.screen, col, (0, y - oy), (SCREEN_WIDTH, y - oy))

    def _draw_stats(self):
        mins = int(self.elapsed) // 60
        secs = int(self.elapsed) % 60
        time_surf = self.font.render(f"{mins:02d}:{secs:02d}", True, WHITE)
        self.screen.blit(time_surf, (SCREEN_WIDTH // 2 - time_surf.get_width() // 2, 10))

        level_surf = self.font.render(f"Level {self.player.level}", True, WHITE)
        self.screen.blit(level_surf, (SCREEN_WIDTH - level_surf.get_width() - 10, 10))

        enemy_surf = self.font.render(f"Enemies: {len(self.enemies)}", True, WHITE)
        self.screen.blit(enemy_surf, (SCREEN_WIDTH - enemy_surf.get_width() - 10, 34))

    def _draw_game_over(self):
        self.screen.fill(BLACK)
        go = self.big_font.render("GAME OVER", True, RED)
        sub = self.font.render(f"Survived {int(self.elapsed)}s  |  Level {self.player.level}  |  Press R to restart", True, WHITE)
        self.screen.blit(go, (SCREEN_WIDTH // 2 - go.get_width() // 2, SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(sub, (SCREEN_WIDTH // 2 - sub.get_width() // 2, SCREEN_HEIGHT // 2 + 10))
        pygame.display.flip()
