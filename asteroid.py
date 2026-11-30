"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Defines the Asteroid and the AsteroidManager that spawns
them. Asteroids tumble down the screen behind the fleet, never touch the
aliens, hurt the ship on contact and can be destroyed by the player's bullets.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 29, 2026
"""
import math
import random
import pygame
from pygame.sprite import _Group, Sprite
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Asteroid(Sprite):
    """A rock that tumbles down the screen. Bigger rocks take more hits to destroy"""

    def __init__(self, game: "AlienInvasion", x: float, size: int, speed: float, drift: float, spin: float):
        """Creates an asteroid just above the screen at x"""
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings
        self.size = size
        self.speed = speed
        self.drift = drift
        self.spin = spin
        self.angle = 0.0

        if size < 45:
            self.health = 1
        elif size < 60:
            self.health = 2
        else:
            self.health = 3

        self.base_image = self._make_image(size)
        self.image = self.base_image
        self.rect = self.image.get_rect(center=(int(x), -size))
        self.x = float(self.rect.centerx)
        self.y = float(self.rect.centery)

    def _make_image(self, size):
        """Draws the asteroid"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        center = size / 2
        sides = 10
        points = []
        for i in range(sides):
            point_angle = 2 * math.pi * i / sides
            radius = (size / 2) * random.uniform(0.7, 1.0)
            points.append((center + radius * math.cos(point_angle),
                           center + radius * math.sin(point_angle)))
        pygame.draw.polygon(surface, self.settings.asteroid_color, points)
        pygame.draw.polygon(
            surface, self.settings.asteroid_outline, points, 3)
        return surface

    @property
    def hitbox(self):
        """A squares smaller than the actually image, used to determine collision with the ship"""
        side = int(self.size * self.settings.asteroid_hitbox_ratio)
        box = pygame.Rect(0, 0, side, side)
        box.center = self.rect.center
        return box

    def take_hit(self, damage: int = 1):
        """Removes health from the asteroid. Returns true if it is destroyed"""
        self.health -= damage
        if self.health <= 0:
            self.kill()
            return True
        return False

    def update(self):
        """Moves the asteroid down, drifts it sidewats and spins it"""
        self.y += self.speed
        self.x += self.drift
        self.angle = (self.angle + self.spin) % 300
        self.image = pygame.transform.rotate(self.base_image, self.angle)
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))

    def draw_asteroid(self):
        """Draws the asteroid to the screen"""
        self.screen.blit(self.image, self.rect)
