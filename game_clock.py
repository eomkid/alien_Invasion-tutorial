"""
Program Name: Alien Invasion
Author: Brandon Barrett
Purpose: Tracks games time, excluding time spent paused. Timers for alien fire
rate, spawning and invunerablity will use this clock so they don't keep ticking
while the game is paused.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 13, 2026
"""

import pygame


class GameClock:
    """A clock that stops counting when the game is paused"""

    def __init__(self):
        """Starts the clock with no paused time stored"""
        self.paused_total = 0
        self.paused_started = None

    def now(self):
        """Provides game time, minus time spent paused"""
        current_time = pygame.time.get_ticks()
        if self.paused_started is not None:
            current_time = self.paused_started
        return current_time - self.paused_total

    def paused(self):
        """Freezes the clock at the current time"""
        if self.paused_started is not None:
            self.paused_started = pygame.time.get_ticks()

    def resume(self):
        """Unfreezes the clock and adds the time spent paused to the total to subtract"""
        if self.paused_started is not None:
            self.paused_total += pygame.time.get_ticks() - self.paused_started
            self.paused_started = None
