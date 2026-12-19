"""
Name: Michael Ko
File Name: settings.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 11/15/2026 (12/18/2026)
Purpose: Stores game settings (screen, ship, laser, and alien)
Starter Code: Based on the Textbook
- Watched Video(s) in Blackboard under Chapter 12: Alien Invasion Tutorials
- Based on the Chapter 14 videos located in Unit 8 on Blackboard
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

from pathlib import Path
import pygame

class Settings:
    """A class to store all settings for Alien Invasion."""
    def __init__(self):
        """Initializes the game settings."""
        self._init_screen_settings()
        self._init_ship_settings()
        self._init_bullet_settings()
        self._init_alien_settings()
        self._init_difficulty_settings()
        self._init_ui_settings()
        self.initialize_dynamic_settings()

    def _init_screen_settings(self):
        """Sets the screen size and background image."""
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_file = Path(__file__).parent / 'images' / 'background.png'

    def _init_ship_settings(self):
        """Sets the ship's image and number of lives."""
        self.ship_limit = 3
        self.ship_file = Path.cwd() / 'images' / 'spaceship.png'

    def _init_bullet_settings(self):
        """Sets the laser's image, size, and how many can be on screen."""
        self.bullet_width = 15
        self.bullet_height = 45
        self.bullets_allowed = 5
        self.bullet_file = Path.cwd() / 'images' / 'laser.png'

    def _init_alien_settings(self):
        """Sets the alien's image, size, and the fleet spacing."""
        self.alien_file = Path.cwd() / 'images' / 'alien1.png'
        self.alien_width = 60
        self.alien_height = 80

        # Fleet formation
        self.fleet_spacing = 1.1

    def _init_difficulty_settings(self):
        """Sets how quickly the game gets harder, and its limits."""
        # How quickly the game speeds up
        self.speedup_scale = 1.15
        # How quickly the alien point values increase
        self.score_scale = 1.5

        # Progressive difficulty limits
        self.max_fleet_rows = 8
        self.drop_speed_increase = 3
        self.max_drop_speed = 30

    def _init_ui_settings(self):
        """Sets the Play button, web-safe font, HUD, and high-score file."""
        # Play button settings
        self.button_w = 200
        self.button_h = 50
        self.button_color = (210, 210, 215)

        # Text and font settings
        # Web-safe font
        self.text_color = (85, 205, 110)
        self.button_font_size = 48
        self.HUD_font_size = 30
        self.font_name = 'couriernew, courier, monospace'
        self.font_file = pygame.font.match_font(self.font_name, bold = True)

        # HUD life icons
        self.life_icon_h = 40

        # Saved high-score file
        self.scores_file = Path.cwd() / 'file' / 'scores.json'

    def initialize_dynamic_settings(self):
        """Initializes settings that change throughout the game."""
        self.ship_speed = 2.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.5

        # The fleet starts small and drops slowly on level 1.
        self.fleet_rows = 4
        self.fleet_drop_speed = 10

        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1

        # Scoring settings
        self.alien_points = 50

    def increase_speed(self):
        """Makes the next level harder: faster, bigger fleet, faster drops."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        # Adds one row to the wedge, up to the maximum.
        self.fleet_rows = min(self.fleet_rows + 1, self.max_fleet_rows)

        # Drops further at each edge, up to the maximum.
        self.fleet_drop_speed = min(
            self.fleet_drop_speed + self.drop_speed_increase,
            self.max_drop_speed)

        self.alien_points = int(self.alien_points * self.score_scale)