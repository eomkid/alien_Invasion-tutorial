import pygame
import random
from pygame.sprite import _Group, Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Pickup(Sprite):
    """A pickup item that spawns at a designated point on the screens then falls down """

    def __init__(self, game: "AlienInvasion", kind: str, x: float, y: float):
        """Spawns a pickup object of the given kind at the specified x and y """
        super().__init__()
