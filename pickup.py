"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: This module handles pickups that the player can use to combat 
enemies. It handles the object itself as well as controlling spawning,
alien drops and checking if a power up has been collected.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 29, 2026
"""
import pygame
import random
from pygame.sprite import Group, Sprite
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Pickup(Sprite):
    """A pickup item that spawns at a designated point on the screens then falls down """

    def __init__(self, game: "AlienInvasion", kind: str, x: float, y: float):
        """Creates a pickup object of the given kind at the specified x and y """
        super().__init__()
        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.kind = kind

        self.image = pygame.Surface(
            (self.settings.pickup_w, self.settings.pickup_h))
        self.image.fill(self.settings.pickup_colors[kind])

        pygame.draw.rect(self.image, (255, 255, 255), self.image.get_rect(), 2)
        self.rect = self.image.get_rect()
        self.rect.midtop = (int(x), int(y))
        self.y = float(self.rect.y)

    def update(self):
        """Moves the pickup down the screen."""
        self.y += self.settings.pickup_speed
        self.rect.y = int(self.y)

    def draw_pickup(self):
        """Draws the pickup to the screen"""
        self.screen.blit(self.image, self.rect)


class PickupManager:
    """Controls pickups: Responsible for spawning and handling the collection of them"""

    def __init__(self, game: "AlienInvasion"):
        """Sets up a empty pickup group and the spawn timer."""
        self.game = game
        self.settings = game.settings
        self.pickups = pygame.sprite.Group()
        self.last_spawn = pygame.time.get_ticks()

    def _choose_kind(self):
        """Picks a random kind using the weights in settings.
        Shields and lifes are rare. Lives are left out if the player is at 
        their cap, and a shield is left out when the player already has one"""

        weights = dict(self.settings.pickup_weights)
        stats = self.game.game_stats
        if stats.ships_left >= stats.max_ships:
            weights.pop("life", None)
        if self.game.ship.has_shield:
            weights.pop("shield", None)
        return random.choice(list(weights), weights=list(weights.values()))[0]

    def spawn_pickup(self, x=None, y=None, kind=None):
        """Spawns a single pickup. Any parameters not given are randomly assigned.

        Allowing for parameters to be taken from other sources such as the location of a killed alien
        """
        if x is None:
            half_w = self.settings.pickup_w//2
            x = random.randint(half_w, self.settings.screen_w - half_w)
        if y is None:
            y = -self.settings.pickup_h
        if kind is None:
            kind = random.choice(self.settings.pickup_kinds)
        self.pickups.add(Pickup(self.game, kind, x, y))

    def try_drop(self, x, y):
        """Gives an alien a chance to produce a drop when it killed at its location"""
        if random.random() < self.settings.alien_drop_chance:
            self.spawn_pickup(x, y)

    def update(self):
        """Spawns the pickups on a timer, moves them, and removes any that fall off the screen"""
        now = pygame.time.get_ticks()
        if now - self.last_spawn >= self.settings.pickup_spawn_rate:
            self.spawn_pickup()
            self.last_spawn = now

        self.pickups.update()
        for pickup in self.pickups.copy():
            if pickup.rect.top >= self.settings.screen_h:
                self.pickups.remove(pickup)

    def check_collection(self, ship):
        """Removes pickups touching the ship and returns a list of their kinds"""
        collected = pygame.sprite.spritecollide(
            ship, self.pickups, True)  # type: ignore
        return [pickup.kind for pickup in collected]

    def draw(self):
        """Draw the pickups"""
        for pickup in self.pickups:
            pickup.draw_pickup()

    def reset(self):
        """Clears all pickups and resets the spawn timer"""
        self.pickups.empty()
        self.last_spawn = pygame.time.get_ticks()
