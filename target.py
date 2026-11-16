"""
Program Name: Alien Invasion - Track 1
Author: Brandon Barrett
Purpose: Defines stationary Target sprites and the TargetField that builds
    them. Used for Milestone 1 as dummy enemies so the new weapons can be
    tested before the alien fleet is brought back in Milestone 2.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 15, 2026
"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Target(Sprite):
    """A stationary target that is destroyed when hit by a bullet"""

    def __init__(self, game: 'AlienInvasion', x: float, y: float):
        """Create a target with its top left at (x, y)"""
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.image.load(self.settings.target_file)
        self.image = pygame.transform.scale(
            self.image, (self.settings.target_w, self.settings.target_h))

        self.rect = self.image.get_rect()
        self.rect.topleft = (int(x), int(y))

    def draw_target(self):
        """Draw the target on the screen"""
        self.screen.blit(self.image, self.rect)


class TargetField:
    """Manages the grid of stationary targets"""

    def __init__(self, game: 'AlienInvasion') -> None:
        """Create the target group and fill it with a grid of stationary targets"""
        self.game = game
        self.settings = game.settings
        self.targets = pygame.sprite.Group()
        self.create_targets()

    def create_targets(self):
        """Fill the group with a centered grid of targets"""
        width = self.settings.target_w
        height = self.settings.target_h
        gap = self.settings.target_gap
        cols = self.settings.target_cols
        rows = self.settings.target_rows
