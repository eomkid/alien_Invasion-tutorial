"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Defines the Alien sprite. Aliens stay in place, 
have a health value shown by a colored tint, they also
flash as a warning to the player before they fire
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 13, 2026

"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet


class Alien(Sprite):
    """A single alien in the fleet"""

    def __init__(self, fleet: 'AlienFleet', x: float, y: float, health: int = 1):
        """Creates an alien with it top left at (x,y) and the give health"""
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.base_image = pygame.image.load(
            self.settings.alien_file).convert_alpha()
        self.base_image = pygame.transform.scale(
            self.base_image, (self.settings.alien_w, self.settings.alien_h))

        self.rect = self.base_image.get_rect()
        self.rect.x = int(x)
        self.rect.y = int(y)

        self.health = health
        self.points = self.settings.alien_points * health
        self.tracking = False
        self._update_image()

    def _update_image(self):
        """Builds the alien's image so its tint matches its current health

        Also build the flash to indicate that the alien will fire"""
        tint = self.settings.alien_health_tints.get(
            self.health, (255, 255, 255))
        self.image = self.base_image.copy()
        self.image.fill(tint, special_flags=pygame.BLEND_RGB_MULT)

        self.flash_image = self.image.copy()
        self.flash_image.fill((90, 90, 90), special_flags=pygame.BLEND_RGB_ADD)

    @property
    def hitbox(self):
        """The rect for collisions"""
        return self.rect

    def take_hit(self, damage: int = 1):
        """Removes health from the alien. Returns True if the alien is destroyed"""
        self.health -= damage
        if self.health <= 0:
            self.kill()
            return True
        self._update_image()
        return False

    def draw_alien(self):
        """Draws the alien, adjusting blinking when the enemy is about to fire """
        if self.tracking:
            blink = self.fleet.game.game_clock.now() // self.settings.tracking_blink
            if blink % 2 == 0:
                self.screen.blit(self.flash_image, self.rect)
                return
        self.screen.blit(self.image, self.rect)
