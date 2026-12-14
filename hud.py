"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Draws the text and indicators shown on top of the game.
This includes scores level, lives, the selected weapon
and if a shield is active or not. Also the hud is responsible
for rendering text for the different screens of the game, the menu,
pause and game over screens.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 13, 2026
"""

import pygame
import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class HUD:
    """The HUD of the game, shows lives, level, scores, weapons, shields and any screen text"""

    def __init__(self, game):
        """Initializes the fonts and images to be rendered on the screen"""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.game_stats = game.game_stats
        self.font = pygame.font.Font(
            self.settings.font_file, self.settings.HUD_font_size)
        self.small_font = pygame.font.Font(
            self.settings.font_file, self.settings.HUD_small_font_size)
        self.title_font = pygame.font.Font(
            self.settings.font_file, self.settings.title_font_size)
        self.padding = 20

        self._setup_life_image()
        self._setup_overlay()
        self._prep_controls()

        self._last_scores = None
        self._last_level = None
        self._last_loadout = None
        self.update()

    def _setup_life_image(self):
        """Loads the small ship icon for lives and a faded version for empty slots"""
        self.life_image = pygame.image.load(
            self.settings.ship_file).convert_alpha()
        self.life_image = pygame.transform.scale(
            self.life_image, (self.settings.life_w, self.settings.life_h))
        self.life_rect = self.life_image.get_rect()

        self.empty_life_image = self.life_image.copy()
        self.empty_life_image.fill(
            (255, 255, 255, self.settings.empty_life_backdrop), special_flags=pygame.BLEND_RGBA_MULT)

    def _setup_overlay(self):
        """Builds a see through dark later drawn over the screen when the game is pause or on the game over screen"""
        self.overlay = pygame.Surface(self.boundaries.size, pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, self.settings.overlay_alpha))

    def _prep_controls(self):
        """Displays a list of the controls on the menu and pause screen"""
        self.control_lines = []
        key_width = 0
        action_width = 0
        for key, action in self.settings.controls.items():
            key_image = self.small_font.render(
                key, True, self.settings.control_color, None)
            action_image = self.small_font.render(
                action, True, self.settings.text_color, None)
            self.control_lines.append((key_image, action_image))
            key_width = max(key_width, key_image.get_width())
            action_width = max(action_width, action_image.get_width())
        self.control_key_width = key_width
        self.control_width = key_width + self.settings.control_gap + action_width
        self.control_line_height = self.small_font.get_linesize() + 4

    def update(self):
        """Only updates the displayed text when a value changes"""
        stats = self.game_stats
        scores = (stats.score, stats.max_score, stats.hi_score)
        if scores != self._last_scores:
            self.update_scores()
            self._last_scores = scores

        if stats.level != self._last_level:
            self.update_level()
            self._last_level = stats.level

        loadout = self._get_loadout()
        if loadout != self._last_loadout:
            self._update_weapon_text()
            self._update_shield_text()
            self._last_loadout = loadout

    def _get_loadout(self):
        """Checks with the arsenal to see what current weapon and shield status of the ship"""
        ship = self.game.ship
        arsenal = ship.arsenal
        return (arsenal.selected_weapon, tuple(arsenal.ammo.values()), ship.has_shield)

    def update_scores(self):
        """Calls for all scores to be updated"""
        self._update_max_score()
        self._update_score()
        self._update_hi_score()

    def _update_score(self):
        """Updates score"""
        score_str = f"Score: {self.game_stats.score: ,.0f}"
        self.score_image = self.font.render(
            score_str, True, self.settings.text_color, None)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.max_score_rect.bottom + self.padding

    def _update_max_score(self):
        """Updates max score"""
        max_score_str = f"Max-Score: {self.game_stats.max_score: ,.0f}"
        self.max_score_image = self.font.render(
            max_score_str, True, self.settings.text_color, None)
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding

    def _update_hi_score(self):
        """Updates hiscore"""
        hi_score_str = f"Hi-Score: {self.game_stats.hi_score: ,.0f}"
        self.hi_score_image = self.font.render(
            hi_score_str, True, self.settings.text_color, None)
        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_level(self):
        """Updates level display"""
        level_str = f"Level: {self.game_stats.level: ,.0f}"
        self.level_image = self.font.render(
            level_str, True, self.settings.text_color, None)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.padding
        self.level_rect.top = self.life_rect.bottom + self.padding

    def _update_weapon_text(self):
        """Renders the selected weapon and the ammo of every weapon.
        The selected weapon is the large line and the small line lists every
        weapon with the selected one in brackets"""
        arsenal = self.game.ship.arsenal
        selected = arsenal.selected_weapon
        if arsenal.ammo[selected] > 0:
            weapon_str = f"Weapon: {selected.title()} x{arsenal.ammo[selected]}"
        else:
            weapon_str = "Weapon: None"
        self.weapon_image = self.font.render(
            weapon_str, True, self.settings.text_color, None)
        parts = []
        for kind, ammo in arsenal.ammo.items():
            label = f"{kind.title()}: {ammo}"
            if kind == selected and ammo > 0:
                label = f"[{label}]"
            parts.append(label)
        self.weapon_list_image = self.small_font.render(
            "  ".join(parts), True, self.settings.text_color, None)
        self.weapon_list_rect = self.weapon_list_image.get_rect()
        self.weapon_list_rect.left = self.padding
        self.weapon_list_rect.bottom = self.boundaries.bottom - self.padding
        self.weapon_rect = self.weapon_image.get_rect()
        self.weapon_rect.left = self.padding
        self.weapon_rect.bottom = self.weapon_list_rect.top - 6

    def _update_shield_text(self):
        """Renders 'Shield Active' above the weapon text, only while there is a shield"""
        if self.game.ship.has_shield:
            self.shield_image = self.font.render(
                "SHIELD ACTIVE", True, self.settings.shield_color, None)
            self.shield_rect = self.shield_image.get_rect()
            self.shield_rect.left = self.padding
            self.shield_rect.bottom = self.weapon_rect.top - 10
        else:
            self.shield_image = None

    def _draw_lives(self):
        """Draws a bright ship for every life and a faded one for each empty slot"""
        current_x = self.padding
        current_y = self.padding
        for slot in range(self.game_stats.max_ships):
            if slot < self.game_stats.ships_left:
                self.screen.blit(self.life_image, (current_x, current_y))
            else:
                self.screen.blit(self.empty_life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.settings.life_gap

    def draw(self):
        """Draws the scores, levels, lives, weapons and shield during gameplay"""
        self.update()
        self.screen.blit(self.hi_score_image, self.hi_score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self._draw_lives()
        self.screen.blit(self.weapon_image, self.weapon_rect)
        self.screen.blit(self.weapon_list_image, self.weapon_list_rect)
        if self.shield_image is not None:
            self.screen.blit(self.shield_image, self.shield_rect)

    def _draw_centered_text(self, text, y_offset, font, color):
        """Draws text centered across the screen"""
        image = font.render(text, True, color, None)
        rect = image.get_rect()
        rect.center = (self.boundaries.centerx,
                       self.boundaries.centery + y_offset)
        self.screen.blit(image, rect)

    def draw_controls(self):
        """Draws the list of keys and what they do in the bottom right"""
        left = self.boundaries.right - self.padding - self.control_width
        top = (self.boundaries.bottom - self.padding
               - self.control_line_height * len(self.control_lines))
        for index, (key_image, action_image) in enumerate(self.control_lines):
            y = top + index * self.control_line_height
            self.screen.blit(key_image, (left, y))
            self.screen.blit(
                action_image, (left + self.control_key_width + self.settings.control_gap, y))

    def draw_menu(self):
        """Draws the title and controls for the start screen"""
        self._draw_centered_text(
            self.settings.title, -120, self.title_font, self.settings.text_color)
        self.draw_controls()

    def draw_pause(self):
        """Darkens the game and draws the pause text and controls"""
        self.screen.blit(self.overlay, (0, 0))
        self._draw_centered_text(
            "Paused", -120, self.title_font, self.settings.text_color)
        self.draw_controls()

    def draw_game_over(self):
        """Darkens the game and draws the game over text and the final score"""
        self.screen.blit(self.overlay, (0, 0))
        self._draw_centered_text(
            "Game Over", -150, self.title_font, self.settings.text_color)
        score_str = f"Final Score: {self.game_stats.score: ,.0f}"
        self._draw_centered_text(
            score_str, -90, self.font, self.settings.text_color)
        if self.game_stats.new_hi_score:
            self._draw_centered_text(
                "New Hi-Score!", -60, self.font, self.settings.new_hi_score_color)
