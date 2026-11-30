"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Defines the bullets fired by aliens. They travel down
and can be be angled towards the player
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: Novemeber 29, 2026
"""
import math
import pygame
from pygame.sprite import Group, Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class EnemyBullet(Sprite):
    """A bullet fired by the aliens. An angle of 0 indicated a shot fired straight down"""

    def __init__(self, game: "AlienInvasion", position: tuple, angle: float = 0):
        """Creats a bullet with its top middle at a position, directed by a particular angle.
           Positives angles are right, negative are left"""
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings
        self.angle_rad = math.radians(angle)

        self.image = pygame.image.load(
            self.settings.bullet_file).convert_alpha()
        self.image = pygame.transform.scale(
            self.image, (self.settings.enemy_bullet_w, self.settings.enemy_bullet_h))
        self.image = pygame.transform.rotate(self.image, 180 + angle)
        self.image.fill((150, 0, 0), special_flags=pygame.BLEND_RGB_ADD)

        self.rect = self.image.get_rect()
        self.rect.midtop = position
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    @property
    def hitbox(self):
        """The rect used for collisions"""
        return self.rect

    def update(self):
        """Moves the bullet along its direction of travel"""
        speed = self.settings.enemy_bullet_speed
        self.x += speed * math.sin(self.angle_rad)
        self.y += speed * math.cos(self.angle_rad)
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def draw_bullet(self):
        """Draws the bullet to the screen"""
        self.screen.blit(self.image, self.rect)
