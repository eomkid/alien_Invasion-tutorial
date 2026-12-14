"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Builds the alien fleet and controls how it fights back> The fleet stays in place.
On a random timer, the lowest alien of a random column flashes then fires, never being the
same alien twice in a row. Some shots will be aimed at the player.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 13, 2026
"""
import pygame
import math
import random
from typing import TYPE_CHECKING
from alien import Alien
from enemy_bullet import EnemyBullet

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class AlienFleet:
    """Holds the aliens, and controls when they fire and their bullets"""

    def __init__(self, game: 'AlienInvasion') -> None:
        """Sets up the groups and the firing state, then builds the fleet"""
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()

        self.shooter = None
        self.last_shooter = None
        self.next_fire_time = 0

        self.create_fleet()

    def create_fleet(self):
        """Builds the fleet and restarts the firing timer"""
        self.fleet.empty()
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_w = self.settings.screen_w
        screen_h = self.settings.screen_h

        fleet_w, fleet_h = self.calculate_fleet_size(
            alien_w, screen_w, alien_h, screen_h)
        x_offset, y_offset = self.calculate_offset(
            alien_w, alien_h, screen_w, fleet_w, fleet_h)

        self._create_rectangle_fleet(
            alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset)
        self._reset_fire_timer()

    def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
        """Creates a gird of the aliens, giving each row its own health"""
        for row in range(fleet_h):
            for col in range(fleet_w):
                current_x = alien_w * col + x_offset
                current_y = alien_h * row + y_offset
                if col % 2 == 0 or row % 2 == 0:
                    continue
                health = self._health_for_row(row//2)
                self._create_alien(current_x, current_y, health)

    def _health_for_row(self, row_value):
        """Returns the health for a visible row, counting the top row as 0"""
        healths = self.settings.alien_row_health
        return healths[min(row_value, len(healths) - 1)]

    def calculate_offset(self, alien_w, alien_h, screen_w, fleet_w, fleet_h):
        """Works out how far to shift the fleet so it is centered"""
        half_screen = self.settings.screen_h//2
        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h
        x_offset = int((screen_w - fleet_horizontal_space)//2)
        y_offset = int((half_screen - fleet_vertical_space)//2)
        return x_offset, y_offset

    def calculate_fleet_size(self, alien_w, screen_w, alien_h, screen_h):
        """Works out howe many columns and rows of aliens fit on the screen"""
        fleet_w = (screen_w//alien_w)
        fleet_h = ((screen_h/2)//alien_h)

        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2

        if fleet_h % 2 == 0:
            fleet_h -= 1
        else:
            fleet_h -= 2

        return int(fleet_w), int(fleet_h)

    def _create_alien(self, current_x: int, current_y: int, health: int):
        """Creates one alien and adds it ot the fleet"""
        new_alien = Alien(self, current_x, current_y, health)

        self.fleet.add(new_alien)

    def _random_delay(self):
        """Returns a random time, in milliseconds between alien shots"""
        return random.randint(int(self.settings.enemy_fire_delay_min), int(self.settings.enemy_fire_delay_max))

    def _reset_fire_timer(self):
        """Clears who is shooting and schedules the first shot of a new fleet"""
        self.shooter = None
        self.last_shooter = None
        self.next_fire_time = (self.game.game_clock.now() +
                               self.settings.enemy_fire_start_delay)

    def update_fleet(self):
        """Deals with alien firing and moves the alien bullets each frame"""
        self._update_shooting()
        self.enemy_bullets.update()
        self._remove_bullets_offscreen()

    def _update_shooting(self):
        """Picks a shooter, warns with a flash, then fires when the timer is up"""
        if not self.fleet:
            return
        now = self.game.game_clock.now()

        if self.shooter is not None and not self.shooter.alive():
            self.shooter = None

        if self.shooter is None and now >= self.next_fire_time - self.settings.tracking_time:
            self.shooter = self._choose_shooter()
            if self.shooter is not None:
                self.shooter.tracking = True

        if self.shooter is not None and now >= self.next_fire_time:
            self._fire_from(self.shooter)
            self.shooter.tracking = False
            self.last_shooter = self.shooter
            self.shooter = None
            self.next_fire_time = now + self._random_delay()

    def _choose_shooter(self):
        """Picks a ranndom alien from the lowest alien in each column.
        The alien that fired last is skipped unless it is the only alien left
        """
        front_line = {}
        for alien in self.fleet:
            column = alien.rect.x
            lowest = front_line.get(column)
            if lowest is None or alien.rect.y > lowest.rect.y:
                front_line[column] = alien

        allowed = [alien for alien in front_line.values(
        ) if alien is not self.last_shooter]
        if not allowed:
            allowed = list(front_line.values())
        if not allowed:
            return None
        return random.choice(allowed)

    def _fire_from(self, alien):
        """Fires a bullet from the alien, sometime aimed directly at the player"""
        angle = 0
        if random.random() < self.settings.aimed_shot_chance:
            angle = self._aim_angle(alien)
        bullet = EnemyBullet(self.game, alien.rect.midbottom, angle)
        self.enemy_bullets.add(bullet)
        self.game.enemy_fire_sound.play()
        self.game.enemy_fire_sound.fadeout(250)

    def _aim_angle(self, alien):
        """Returns the angle, in degrees from directly down, that points at the player"""
        ship = self.game.ship
        fx = ship.rect.centerx - alien.rect.centerx
        fy = max(ship.rect.centery - alien.rect.bottom, 1)
        angle = math.degrees(math.atan2(fx, fy))
        limit = self.settings.max_aim_angle
        return max(-limit, min(limit, angle))

    def _remove_bullets_offscreen(self):
        """Removes enemy bullets that has left the screen"""
        for bullet in self.enemy_bullets.copy():
            if (bullet.rect.top >= self.settings.screen_h
                    or bullet.rect.right <= 0
                    or bullet.rect.left >= self.settings.screen_w):
                self.enemy_bullets.remove(bullet)

    def draw(self):
        """Draws the aliens and then the enemy bullets"""
        alien: 'Alien'
        for alien in self.fleet:
            alien.draw_alien()
        for bullet in self.enemy_bullets:
            bullet.draw_bullet()

    def check_destroyed_status(self):
        """Returns True once the fleet has been destroyed"""
        return not self.fleet
