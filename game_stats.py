"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Tracks the players lives and level. The most lives the player
can hold grows with the number of levels completed in a run.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 29, 2026
"""

import json

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class GameStats():
    """Keeps track of lives, level and score for the game"""

    def __init__(self, game: 'AlienInvasion'):
        """Sets up the stats. Loads the saved hiscore"""
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        # self.init_saved_scores()
        self.reset_stats()

    def init_saved_scores(self):
        """Loads the hiscore from a saved file, creating the file if needed"""
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.stat().st_size > 20:
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score', 0)
        else:
            self.hi_score = 0
            self.save_scores()
            # save the file

    def save_scores(self):
        """Saves hiscore to the score file"""
        scores = {
            'hi_score': self.hi_score
        }
        contents = json.dumps(scores, indent=4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f"File Not Found:{e}")

    def reset_stats(self):
        """Resets lives, score and level for a new game and shows the starting lives"""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1
        self.print_lives()

    @property
    def max_ships(self):
        """The most lives the player can hold right now.
        The values starts at the default that being starting ship count
        and goes up by 1 every few levels completed, 
        this value is determined in the settings"""
        levels_completed = self.level - 1
        return (self.settings.starting_ship_count + levels_completed//self.settings.lives_cap_level)

    def print_lives(self):
        """Shows the current lives in the console as to not go over the scope of this milestone"""
        print(f"HUD => Lives: {self.ships_left}/{self.max_ships}")

    def lose_life(self):
        """Takes away a life. Returns true if the player still has lives left"""
        self.ships_left -= 1
        self.print_lives()
        return self.ships_left > 0

    def add_life(self):
        """Gives an extra life if the player is under the cap. Return true if one was added"""
        if self.ships_left >= self.max_ships:
            return False
        self.ships_left += 1
        self.print_lives()
        return True

    def update(self, collisions):
        """Updates the score, max score and hiscore after aliens are killed"""
        # update score
        self._update_score(collisions)
        # update max_score
        self._update_max_score()
        # update hi_score
        self._update_hi_score()

    def _update_max_score(self):
        """Raises the max score if the current score is higher"""
        if self.score > self.max_score:
            self.max_score = self.score

    def _update_hi_score(self):
        """Raises the hiscore if the cureent score is higher"""
        if self.score > self.hi_score:
            self.hi_score = self.score

    def _update_score(self, collisions):
        """Adds points for every alien killed"""
        for alien in collisions.values():
            self.score += self.settings.alien_points

    def update_level(self):
        """ Goes up a level in the game"""
        self.level += 1
