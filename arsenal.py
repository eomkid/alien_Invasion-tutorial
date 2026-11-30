"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: This file manages bullet kinds and actually firing them.
It also handles the management of special kinds of bullets and tracking
collision between bullets and other entities
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 29, 2026
"""
import pygame
from bullet import Bullet
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Arsenal:
    """Holds the active bullets and the ammo for each special weapon"""

    def __init__(self, game: 'AlienInvasion') -> None:
        """Sets up the bullet group and an empty ammo container for special weapons"""
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()
        self.ammo = {kind: 0 for kind in self.settings.pickup_kinds}
        self.selected_weapon = self.settings.pickup_kinds[0]

    def update_arsenal(self):
        """Moves all the bullets and calls for the removal of bullets that have left the screen"""
        self.arsenal.update()
        self._remove_bullets_offscreen()

    def _remove_bullets_offscreen(self):
        """Removes the bullets that have left the screen """
        for bullet in self.arsenal.copy():
            if (bullet.rect.bottom <= 0
                or bullet.rect.right <= 0
                    or bullet.rect.left >= self.settings.screen_w):
                self.arsenal.remove(bullet)

    def draw(self):
        """Draws each bullet"""
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self):
        """Fires a normal bullet if under the cap. Returns True if fired"""
        if len(self.arsenal) < self.settings.bullet_amount:
            new_bullet = Bullet(self.game)
            self.arsenal.add(new_bullet)
            return True
        return False

    def check_hits(self, targets):
        """Damages every alien hit by a bullet.

        Check if aliens were hit method and return True if destroyed
        Also keeps track aliens hit, and which of them get destroyed

        Normal bullets are destroyed after hitting a singling alien

        Piercing bullets survive until they leave the screen and only damage
        an alien once per bullet"""

        destroyed = []
        was_hit = False

        hits = pygame.sprite.groupcollide(targets, self.arsenal, False, False)
        for target, bullets in hits.items():
            for bullet in bullets:
                if not bullet.alive() or not target.alive():
                    continue
                if bullet.piercing:
                    if target in bullet.hit_targets:
                        continue
                    bullet.hit_targets.add(target)
                else:
                    bullet.kill()
                was_hit = True
                if target.take_hit():
                    destroyed.append(target)
        return was_hit, destroyed

    def add_ammo(self, kind):
        """Adds the ammo from a collected pickup of the given kind"""
        if self.ammo[self.selected_weapon] == 0:
            self.selected_weapon = kind
        self.ammo[kind] += self.settings.ammo_per_pickup[kind]
        print(f"HUD => ammo: {self.ammo}, Selected: {self.selected_weapon}")

    def cycle_weapon(self):
        """Switch to the next special weapon that has ammo left."""
        kinds = self.settings.pickup_kinds
        start = kinds.index(self.selected_weapon)
        for step in range(1, len(kinds) + 1):
            candidate = kinds[(start + step) % len(kinds)]
            if self.ammo[candidate] > 0:
                self.selected_weapon = candidate
                break
        print(f"HUD => Weapon Selected: {self.selected_weapon}")

    def fire_special(self):
        """Fire the selected special weapon. Returns True if it fired"""
        if self.ammo[self.selected_weapon] <= 0:
            return False

        if self.selected_weapon == "spread":
            self._fire_spread()
        elif self.selected_weapon == "pierce":
            self._fire_pierce()

        self.ammo[self.selected_weapon] -= 1
        if self.ammo[self.selected_weapon] == 0:
            self.cycle_weapon()
        print(f"HUD => ammo: {self.ammo}, Selected: {self.selected_weapon}")
        return True

    def _fire_spread(self):
        """Fires three bullets, one straight ahead and the other 2 off to the sides."""
        angle = self.settings.spread_angle
        for bullet_angle in (-angle, 0, angle):
            self.arsenal.add(Bullet(self.game, bullet_angle))

    def _fire_pierce(self):
        """Fires a single bullet that isnt immediately destroyed after hitting a single alien"""
        self.arsenal.add(Bullet(self.game, piercing=True))

    def reset_ammo(self):
        """Sets all special ammo back to zero"""
        for kind in self.ammo:
            self.ammo[kind] = 0
        self.selected_weapon = self.settings.pickup_kinds[0]
