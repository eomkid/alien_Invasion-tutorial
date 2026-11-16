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
