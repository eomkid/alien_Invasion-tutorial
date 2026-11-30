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
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Asteroid(Sprite):
    pass
