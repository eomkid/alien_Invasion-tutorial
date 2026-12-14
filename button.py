"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Creates the button used for the Play, Resume and Restart buttons.
A button is a filled in rectangle with respective text associated with it's
action and that checks for mouse click events.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 12, 2026
"""
import pygame.font

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Button:
    """A clickable button with text, place in the center of the screen"""

    def __init__(self, game: "AlienInvasion", msg):
        """Creates a button around the message (msg) using the font"""
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.font = pygame.font.Font(
            self.settings.font_file, self.settings.button_font_size)
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Renders the messages and sizes the button accordingly"""
        self.msg_image = self.font.render(
            msg, True, self.settings.text_color, None)
        self.msg_image_rect = self.msg_image.get_rect()
        spacing = self.settings.button_spacing
        width = max(self.settings.button_w,
                    self.msg_image_rect.width + spacing * 2)
        height = max(self.settings.button_h,
                     self.msg_image_rect.height + spacing)
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = self.boundaries.center
        self.msg_image_rect.center = self.rect.center

    def draw(self):
        """Draws the button and its messages onto the screen"""
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_click(self, mouse_pos):
        """Returns true, if the mouse is inside the button"""
        return self.rect.collidepoint(mouse_pos)
