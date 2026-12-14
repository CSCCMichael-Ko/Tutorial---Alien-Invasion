"""
Name: Michael Ko
File Name: settings.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 11/15/2026 (11/29/2026)
Purpose: Stores game settings (screen, ship, laser, sound, and alien) and pathlib to the images/sound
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
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Ship settings
        self.ship_limit = 3
        self.ship_file = Path.cwd() / 'images' / 'spaceship.png'

        # Bullet settings
        self.bullet_width = 15
        self.bullet_height = 45
        self.bullets_allowed = 3
        self.bullet_file = Path.cwd() / 'images' / 'laser.png'
        self.laser_sound_file = Path.cwd() / 'sound' / 'laser_fire.wav'

        # Alien settings
        self.alien_file = Path.cwd() / 'images' / 'alien1.png'
        self.alien_width = 60
        self.alien_height = 80

        # Fleet formation
        self.fleet_spacing = 1.1

        # Explosion sound
        self.explosion_sound_file = Path.cwd() / 'sound' / 'explosion.wav'
        self.explosion_volume = 0.6

        # How quickly the game speeds up
        self.speedup_scale = 1.15
        # How quickly the alien point values increase
        self.score_scale = 1.5

        # Progressive difficulty limits
        self.max_fleet_rows = 8         
        self.drop_speed_increase = 3   
        self.max_drop_speed = 30   

        # Play button settings
        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)

        # Text and font settings 
        # Web-safe font
        self.text_color = (60, 255, 140) 
        self.button_font_size = 48
        self.HUD_font_size = 30
        self.font_name = 'couriernew,courier,monospace'
        self.font_file = pygame.font.match_font(self.font_name, bold=True)

        # HUD life icons
        self.life_icon_h = 40

        # Saved high-score file
        self.scores_file = Path.cwd() / 'file' / 'scores.json'

        # Button click sound, background music, endgame music
        self.button_click_file = Path.cwd() / 'sound' / 'button_click.wav'
        self.button_click_volume = 0.7
        self.bgm_file = Path.cwd() / 'sound' / 'background_music.wav'
        self.bgm_volume = 0.4
        self.game_over_music_file = Path.cwd() / 'sound' / 'game_over_music.wav'
        self.game_over_music_volume = 0.5

        self.initialize_dynamic_settings()

        # Background Image
        self.bg_file = Path(__file__).parent / 'images' / 'background.png'

    def initialize_dynamic_settings(self):
        """Initializew settings that change throughout the game."""
        self.ship_speed = 2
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
        """Makew the next level harder: faster, bigger fleet, faster drops."""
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

