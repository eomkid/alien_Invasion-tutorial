"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: This setting files is where most fixed values for the game are stored.
Such as sprites sizes, speed, angles and spawn rates.
As well as spacing between entities
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter

Date Updated: November 29, 2026
"""
from pathlib import Path


class Settings:
    """This class serves as a container for all settings in the game"""

    def __init__(self):
        """Contains all static settings for the game to function properly such as reference to images and sounds"""
        self.name: str = 'Space Police - Track 1: Mechanics '
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'

        self.title = "Space Police"
        self.title_font_size = 72
        self.HUD_small_font_size = 16

        self.life_w = 24
        self.life_h = 36
        self.life_gap = 8
        self.empty_life_backdrop = 70

        self.overlay_alpha = 150
        self.control_color = (255, 215, 0)
        self.control_gap = 16

        self.new_hi_score_color = (255, 215, 0)

        self.controls = {"Arrow Keys": "Move", "Space": "Fires", "X": "Fires Special",
                         "C": "Cycles Weapons", "ESC": "Pauses", "Q": "Quits"}

        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 40
        self.ship_h = 60
        self.ship_max_y = self.screen_h//2
        self.ship_hitbox_shrink = 14

        self.respawn_invulnerable_time = 2500
        self.shield_break_invulnerable_time = 1000
        self.flash_interval = 100

        self.shield_color = (80, 255, 120)
        self.shield_radius = 42

        self.lives_cap_level = 3

        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'
        self.impact_sound = Path.cwd() / 'Assets' / 'sound' / 'impactSound.mp3'

        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'enemy_4.png'
        self.alien_w = 40
        self.alien_h = 40

        self.alien_row_health = [3, 2, 2, 1]
        self.alien_health_tints = {
            1: (255, 255, 255),
            2: (255, 215, 210),
            3: (190, 120, 255)
        }

        self.tracking_time = 300
        self.tracking_blink = 60
        self.max_aim_angle = 60

        self.alien_drop_chance = 0.12

        self.enemy_bullet_w = 14
        self.enemy_bullet_h = 40

        self.asteroid_min_size = 30
        self.asteroid_max_size = 70
        self.asteroid_hitbox_ratio = 0.7
        self.asteroid_file = Path.cwd() / 'Assets' / 'images' / 'Asteroid Brown.png'

        self.pickup_w = 30
        self.pickup_h = 30
        self.pickup_speed = 3
        self.pickup_spawn_rate = 8000
        self.pickup_kinds = ["spread", "pierce"]
        self.pickup_weights = {"spread": 10,
                               "pierce": 8, "shield": 1, "life": 1}
        self.pickup_colors = {"spread": (145, 0, 255), "pierce": (
            255, 140, 0), "shield": (0, 169, 255), "life": (255, 0, 0)}

        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)
        self.button_spacing = 20

        self.text_color = (255, 255, 255)
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.font_file = Path.cwd() / 'Assets' / 'Fonts' / \
            'Silkscreen' / 'Silkscreen-Bold.ttf'

    def initialize_dynamic_settings(self):
        """Contains settings that directly impact gameplay, and can be used as a basis to adjust things such as difficulty"""
        self.ship_speed = 5
        self.starting_ship_count = 3

        self.bullet_w = 25
        self.bullet_h = 80
        self.bullet_speed = 7
        self.bullet_amount = 5

        self.spread_angle = 15
        self.ammo_per_pickup = {"spread": 5, "pierce": 3}

        self.enemy_fire_start_delay = 1500
        self.enemy_fire_delay_min = 500
        self.enemy_fire_delay_max = 3000
        self.enemy_bullet_speed = 5
        self.aimed_shot_chance = 0.3

        self.alien_points = 50
        self.asteroid_points = 25

        self.asteroid_spawn_min = 3000
        self.asteroid_spawn_max = 7000
        self.asteroid_speed_min = 2
        self.asteroid_speed_max = 4

    def increase_difficulty(self):
        """Multiples some dynamic settings to allows for scaling difficulty.
        Additionally alien shots get faster and more frequent, with an increased change to be aimed.
        Asteroid spawn will also increase and start falling faster"""
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.enemy_bullet_speed *= self.difficulty_scale

        self.enemy_fire_delay_max = max(
            1500, self.enemy_fire_delay_max / self.difficulty_scale)
        self.aimed_shot_chance = min(0.8, self.aimed_shot_chance + 0.1)

        self.asteroid_spawn_min = max(
            1500, self.asteroid_spawn_min / self.difficulty_scale)
        self.asteroid_spawn_max = max(
            3500, self.asteroid_spawn_max / self.difficulty_scale)
        self.asteroid_speed_min *= self.difficulty_scale
        self.asteroid_speed_max *= self.difficulty_scale
