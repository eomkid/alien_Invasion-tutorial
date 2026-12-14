"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Main game runs the game loop for the
free-moving ship, special weapon pickups, the static fleet that fire back,
asteroids, lives and level progression. Something are comment out as their
not relevant to the current milestone
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: December 13, 2026
"""
import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet
from asteroid import AsteroidManager
from button import Button
from hud import HUD
from pickup import PickupManager
from game_clock import GameClock

MENU = "Menu"
PLAYING = "Playing"
PAUSED = "Paused"
GAME_OVER = "Game Over"


class AlienInvasion:
    """Overall class that manages the game's assets and behavior."""

    def __init__(self):
        """Sets up pygame, the screen, sounds and every game object"""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        self.game_clock = GameClock()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(
            self.bg, (self.settings.screen_w, self.settings.screen_h))

        self.game_stats = GameStats(self)
        self.HUD = HUD(self)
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

        self.play_button = Button(self, "Play")
        self.resume_button = Button(self, "Resume")
        self.restart_button = Button(self, "Restart")

        self.game_state = MENU
        pygame.mouse.set_visible(True)

    def run_game(self):
        """Runs the main game"""
        while self.running:
            self._check_events()
            if self.game_state == PLAYING:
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
            self.game_state = GAME_OVER
            print("HUD => Game Over - Press R to restart or Q to quit")

    def _respawn_ship(self):
        """Clears dangers like asteroids and shots from the screen
        and puts the ship back, with invulnerability for a short time"""
        self.alien_fleet.enemy_bullets.empty()
        self.asteroids.asteroids.empty()
        self.ship.respawn()

    def _end_game(self):
        """Ends the run, saves the hi score and changes the game state to Game Over"""
        self.game_state = GAME_OVER
        self.game_stats.save_scores()
        pygame.mouse.set_visible(True)

    def _check_projectile_hits(self):
        """Checks the player's shots against aliens and asteroids"""
        alien_hit, destroyed_aliens = self.ship.arsenal.check_hits(
            self.alien_fleet.fleet)
        asteroid_hit, destroyed_asteroids = self.ship.arsenal.check_hits(
            self.asteroids.asteroids)

        if alien_hit or asteroid_hit:
            self.impact_sound.play()
            self.impact_sound.fadeout(500)

        destroyed = destroyed_aliens + destroyed_asteroids
        if destroyed:
            self.game_stats.update(destroyed)

        for alien in destroyed_aliens:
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
        # M2: self.HUD.update_level()

    def pause_game(self):
        """Pauses the game, it's timers and shows the pause screen"""
        self.game_state = PAUSED
        self.game_clock.paused()
        pygame.mouse.set_visible(True)

    def resume_game(self):
        """Unpaused the game, and its timers resuming normal gameplay"""
        self.game_clock.resume()
        self.game_state = PLAYING
        pygame.mouse.set_visible(False)

    def start_new_game(self):
        """Resets everything for a brand new game"""
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.alien_fleet.create_fleet()
        self.alien_fleet.enemy_bullets.empty()
        self.asteroids.reset()
        self.pickups.reset()
        self.ship.arsenal.arsenal.empty()
        self.ship.arsenal.reset_ammo()
        self.ship.reset_state()
        self.game_state = PLAYING
        pygame.mouse.set_visible(False)

    def _update_screen(self):
        """Redraws everything on the screen and flips it to the new frame"""
        self.screen.blit(self.bg, (0, 0))
        if self.game_state != MENU:
            self.asteroids.draw()
            self.alien_fleet.draw()
            self.pickups.draw()
            self.ship.draw()
            self.HUD.draw()

        if self.game_state == MENU:
            self.HUD.draw_menu()
            self.play_button.draw()
        elif self.game_state == PAUSED:
            self.HUD.draw_pause()
            self.resume_button.draw()
        elif self.game_state == GAME_OVER:
            self.HUD.draw_game_over()
            self.restart_button.draw()

        pygame.display.flip()

    def _quit_game(self):
        """Closes the game and saves your score"""
        self.running = False
        self.game_stats.save_scores()
        pygame.quit()
        sys.exit()

    def _check_events(self):
        """Respond to key presses and window events types"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit_game()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked()

    def _check_button_clicked(self):
        """Checks the game state that current button belongs too and acts according based on the state"""
        mouse_pos = pygame.mouse.get_pos()
        if self.game_stats == MENU:
            if self.play_button.check_click(mouse_pos):
                self.start_new_game()
        elif self.game_state == PAUSED:
            if self.play_button.check_click(mouse_pos):
                self.resume_game()
        elif self.game_state == GAME_OVER:
            if self.play_button.check_click(mouse_pos):
                self.start_new_game()

    def _check_keydown_events(self, event):
        """Responds to keys press and other game events"""

        if event.key == pygame.K_q:
            self._quit_game()
            #   self.game_stats.save_scores()
            return

        if event.key == pygame.K_ESCAPE:
            if self.game_state == PLAYING:
                self.pause_game()
            elif self.game_state == PAUSED:
                self.resume_game()

        if event.key == pygame.K_r:
            self.start_new_game()
            return
        if self.game_state != PLAYING:
            return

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

    def _check_keyup_events(self, event):
        """Stops the ship from movement the keys are released"""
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
