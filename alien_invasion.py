"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Main game runs the game loop for the
free-moving ship, special weapon pickups, the static fleet that fire back,
asteroids, lives and level progression. Something are comment out as their
not relevant to the current milestone
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 29, 2026
"""
import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet
from asteroid import AsteroidManager
# M2: from button import Button
# M2: from hud import HUD
from pickup import PickupManager


class AlienInvasion:
    """Overall class that manages the game's assets and behavior."""

    def __init__(self):
        """Sets up pygame, the screen, sounds and every game object"""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(
            self.bg, (self.settings.screen_w, self.settings.screen_h))

        self.game_stats = GameStats(self)
        # M2: self.HUD = HUD(self)
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)

        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.7)

        self.enemy_fire_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.enemy_fire_sound.set_volume(.3)

        self.ship = Ship(self, Arsenal(self))

        self.pickups = PickupManager(self)

        self.alien_fleet = AlienFleet(self)
        self.asteroids = AsteroidManager(self)

        # M2: self.play_button = Button(self, "Play")
        # As the play button is not need for M1 the game state is set to true for the time being

        self.game_active = True
        pygame.mouse.set_visible(False)

    def run_game(self):
        """Runs the main game"""
        while self.running:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self.pickups.update()
                self.alien_fleet.update_fleet()
                self.asteroids.update()
                self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_collisions(self):
        """Runs every collision check"""
        self._check_pickup_collection()
        self._check_player_hit()
        self._check_projectile_hits()
        self._check_level_cleared()

    def _check_pickup_collection(self):
        """Applies the effect of every pickup that the player catches"""
        for kind in self.pickups.check_collection(self.ship):
            if kind in self.settings.pickup_kinds:
                self.ship.arsenal.add_ammo(kind)
            elif kind == "shield":
                self.ship.give_shield()
            elif kind == "life":
                self.game_stats.add_life()

    def _check_player_hit(self):
        """Check if the alien bullets or an asteroid hit the player and handles it"""
        if self.ship.is_invulnerable():
            return

        bullet_hit = self.ship.check_hit(self.alien_fleet.enemy_bullets)
        asteroid_hit = self.ship.check_hit(self.asteroids.asteroids)
        if not (bullet_hit or asteroid_hit):
            return

        self.impact_sound.play()
        self.impact_sound.fadeout(500)

        if not self.ship.take_hit():
            return

        if self.game_stats.lose_life():
            self._respawn_ship()
        else:
            self.game_active = False
            print("HUD => Game Over - Press R to restart or Q to quit")

    def _respawn_ship(self):
        """Clears dangers like asteroids and shots from the screen
        and puts the ship back, with invulnerability for a short time"""
        self.alien_fleet.enemy_bullets.empty()
        self.asteroids.asteroids.empty()
        self.ship.respawn()

    def _check_projectile_hits(self):
        """Checks the player's shots against aliens and asteroids"""
        alien_hit, destroyed_alien = self.ship.arsenal.check_hits(
            self.alien_fleet.fleet)
        asteroid_hit, _ = self.ship.arsenal.check_hits(
            self.asteroids.asteroids)

        if alien_hit or asteroid_hit:
            self.impact_sound.play()
            self.impact_sound.fadeout(500)
            # self.game_stats.update(collisions)
            # self.HUD.update_scores()

        for alien in destroyed_alien:
            self.pickups.try_drop(alien.rect.centerx, alien.rect.centery)

    def _check_level_cleared(self):
        """Starts the next level at a slightly higher difficulty
        once all aliens are defeated"""
        if not self.alien_fleet.check_destroyed_status():
            return
        self.game_stats.update_level()
        self.settings.increase_difficulty()
        self.alien_fleet.create_fleet()
        self.alien_fleet.enemy_bullets.empty()
        self.asteroids.reset()
        self.ship.arsenal.arsenal.empty()

        print(f"HUD => Level {self.game_stats.level}")

        # update game stats level
        # M2: self.game_stats.update_level()
        # update HUD view
        # M2: self.HUD.update_level()

    # M2: def _check_game_status(self):
        # M2: if self.game_stats.ships_left > 0:
        # M2:     self.game_stats.ships_left -= 1
        # M2:     self._reset_level()
        # M2:     sleep(.5)
        # M2: else:
        # M2:     self.game_active = False

    # M2: def _reset_level(self):
    # M2:     self.ship.arsenal.arsenal.empty()
    # M2:     self.alien_fleet.fleet.empty()
    # M2:     self.alien_fleet.create_fleet()

    # M2: def restart_game(self):
    # M2:     self.settings.initialize_dynamic_settings()
    # M2:     self.game_stats.reset_stats()
    # M2:     self.HUD.update_scores()
    # M2:     self._reset_level()
    # M2:     self.pickups.reset()
    # M2:     self.ship.arsenal.reset_ammo()
    # M2:     self.ship._center_ship()
    # M2:     self.game_active = True
    # M2:     pygame.mouse.set_visible(False)

    def _update_screen(self):
        """Redraws everything on the screen and flips it to the new frame"""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        self.pickups.draw()
        self.targets.draw()
        # M2: self.alien_fleet.draw()
        # M2: self.HUD.draw()

        # M2: if not self.game_active:
        # M2:     self.play_button.draw()
        # M2:     pygame.mouse.set_visible(True)

        pygame.display.flip()

    def _check_events(self):
        """Respond to key presses and window events types"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # M2:     self.game_stats.save_scores()
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and self.game_active == True:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            # M2: elif event.type == pygame.MOUSEBUTTONDOWN:
            # M2:     self._check_button_clicked()

    # M2: def _check_button_clicked(self):
    # M2:     mouse_pos = pygame.mouse.get_pos()
    # M2:     if self.play_button.check_click(mouse_pos):
    # M2:         self.restart_game()

    def _check_keydown_events(self, event):
        """Responds to keys press and other game events"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_SPACE:
            if self.ship.fire():
                self.laser_sound.play()
                self.laser_sound.fadeout(250)
        elif event.key == pygame.K_x:
            if self.ship.fire_special():
                self.laser_sound.play()
                self.laser_sound.fadeout(250)
        elif event.key == pygame.K_c:
            self.ship.cycle_weapon()

            # play laser sound
        elif event.key == pygame.K_q:
            self.running = False
        # M2:     self.game_stats.save_scores()
            pygame.quit()
            sys.exit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
