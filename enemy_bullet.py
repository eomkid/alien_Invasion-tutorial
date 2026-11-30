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
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
