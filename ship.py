"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: This files handles ship related things, such as
movement, resposition the ship, controlling and calling weapons to be
fired. It also handles the ship being hit, it's shields the flashing after
being dying to represent invulerability and the ship's hitbox
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 29, 2026
"""
import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal


class Ship:
    """This is the class to represent the player's ship it handles movement and drawing the ship"""

    def __init__(self, game: 'AlienInvasion', arsenal: 'Arsenal'):
        """Loads the ship's image and setups movement conditionals"""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()

        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(
            self.image, (self.settings.ship_w, self.settings.ship_h))

        self.rect = self.image.get_rect()
        self._center_ship()
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self.arsenal = arsenal

        self.has_shield = False
        self.invulnerable_until = 0

    @property
    def hitbox(self):
        """The slightly smaller rect used to decide if the ship was hit or not"""
        shrink = self.settings.ship_hitbox_shrink
        return self.rect.inflate(-shrink, -shrink)

    def _center_ship(self):
        """Put the ship at the bottom center of the play area and, attaches the float values of its rect"""
        self.rect.midbottom = self.boundaries.midbottom
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        """Updates the ship's positions and it's bullets each frame"""
        self._update_ship_movement()
        self.arsenal.update_arsenal()

        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def _update_ship_movement(self):
        """Moves the ship based on direction conditionals"""
        temp_speed = self.settings.ship_speed
        if self.moving_right and self.rect.right < self.boundaries.right:
            self.x += temp_speed
        if self.moving_left and self.rect.left > self.boundaries.left:
            self.x -= temp_speed
        if self.moving_up:
            self.y -= temp_speed
        if self.moving_down:
            self.y += temp_speed
        self.y = max(self.settings.ship_max_y, min(
            self.y, self.boundaries.bottom - self.rect.height))

    def draw(self):
        """Draws the bullets then the ship (blinks while invulnerable), then the shield if the player has one"""
        self.arsenal.draw()
        if self._visible_this_frame():
            self.screen.blit(self.image, self.rect)
        if self.has_shield:
            pygame.draw.circle(self.screen, self.settings.shield_color,
                               self.rect.center, self.settings.shield_radius, 3)

    def _visible_this_frame(self):
        """Returns false on the frames off frames of the flash while the ship is invulnerable"""
        if not self.is_invulnerable():
            return True
        now = self.game.game_clock.now()
        return (now//self.settings.flash_interval) % 2 == 0

    def fire(self):
        """Calls for the arsenal to fire a bullet and returns True if one was fired"""
        return self.arsenal.fire_bullet()

    def fire_special(self):
        """Requests for the arsenal to fire the selected special weapon"""
        return self.arsenal.fire_special()

    def cycle_weapon(self):
        """Requests that the arsenal switch to the next special weapon with ammo"""
        self.arsenal.cycle_weapon()

    def is_invulnerable(self):
        """Returns true while the ship is still being protected after being hit"""
        return self.game.game_clock.now() < self.invulnerable_until

    def start_invulnerability(self, duration):
        """Makes the ship unable to be hurt for a given time"""
        self.invulnerable_until = self.game.game_clock.now() + duration

    def check_hit(self, group):
        """Removes every sprite in the group touching the ship's hitbox.
        Returns True if at least one was touching."""
        hit = False
        ship_box = self.hitbox
        for sprite in group.copy():
            if ship_box.colliderect(sprite.hitbox):
                sprite.kill()
                hit = True
        return hit

    def take_hit(self):
        """Handles the ship being hit. Returns True if the hit costs a life.

        A shield absorbs the hit instead, breaks, and gives a short moment of protection"""
        if self.has_shield:
            self.has_shield = False
            self.start_invulnerability(
                self.settings.shield_break_invulnerable_time)
            print("HUD => Shield: broken")
            return False
        return True

    def respawn(self):
        """Puts the ship back at the start position and makes it flash while protected"""
        self._center_ship()
        self.start_invulnerability(self.settings.respawn_invulnerable_time)

    def give_shield(self):
        """Gives the ship a shield if it doesnt have one. Returns True if one was given"""
        if self.has_shield:
            return False
        self.has_shield = True
        print("HUD => Shield: on")
        return True

    def reset_state(self):
        """Resets the ship for a brand new game"""
        self.has_shield = False
        self.invulnerable_until = 0
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self._center_ship()
