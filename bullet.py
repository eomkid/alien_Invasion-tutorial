"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: This file stores the data related to bullets.
Primarily all calculations done on their movement and controlling it movement
As well as drawing it
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 26, 2026
"""
import pygame
import math
from pygame.sprite import Group, Sprite
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Bullet(Sprite):
    """A bullet fired from the ship. Angle defaults to 0 going directly up from the ship"""

    def __init__(self, game: 'AlienInvasion', angle: float = 0, piercing: bool = False) -> None:
        """Creates a bullet at the tip of the ship, directed by the angle.
        Positive angles go right and negative angles go left
        A piercing bullet is not immediately destroyed upon hitting a single alien
        """
        super().__init__()
        self.piercing = piercing
        self.hit_targets = set()
        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.angle_rad = math.radians(angle)

        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(
            self.image, (self.settings.bullet_w, self.settings.bullet_h))
        self.image = pygame.transform.rotate(self.image, -angle)

        self.rect = self.image.get_rect()
        self.rect.midtop = game.ship.rect.midtop
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        """Updates a bullet to allow it to travel in it intended direction"""
        speed = self.settings.bullet_speed
        self.x += speed * math.sin(self.angle_rad)
        self.y -= speed * math.cos(self.angle_rad)
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def draw_bullet(self):
        """Draw the bullet to the screen"""
        self.screen.blit(self.image, self.rect)
