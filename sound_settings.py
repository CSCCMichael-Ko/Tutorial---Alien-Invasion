"""
Name: Michael Ko
File Name: sound_settings.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: (12/18/2026)
Purpose: Loads and plays game sound effects
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

from pathlib import Path
import pygame

class SoundSettings:
    """This class loads and plays the game sound effects and music."""

    def __init__(self, ai_game):
        """Sets every sound file volume and loads every sound effect."""
        # Sound effect files and volumes
        self.laser_sound_file = Path.cwd() / 'sound' / 'laser_fire.wav'
        self.laser_volume = 0.5
        self.explosion_sound_file = Path.cwd() / 'sound' / 'explosion.wav'
        self.explosion_volume = 0.6
        self.button_click_file = Path.cwd() / 'sound' / 'button_click.wav'
        self.button_click_volume = 0.7

        # Music files and volumes
        self.bgm_file = Path.cwd() / 'sound' / 'background_music.wav'
        self.bgm_volume = 0.4
        self.game_over_music_file = Path.cwd() / 'sound' / 'game_over_music.wav'
        self.game_over_music_volume = 0.5

        self.laser_sound = self._load_sound(self.laser_sound_file, self.laser_volume)
        self.explosion_sound = self._load_sound(self.explosion_sound_file, self.explosion_volume)
        self.button_click_sound = self._load_sound(self.button_click_file, self.button_click_volume)

    def _load_sound(self, sound_file, volume):
        """Loads one sound effect file and set its volume."""
        sound = pygame.mixer.Sound(sound_file)
        sound.set_volume(volume)
        return sound

    def play_laser(self):
        """Plays the laser sound."""
        self.laser_sound.play()
        self.laser_sound.fadeout(250)

    def play_explosion(self):
        """Plays the explosion sound when a laser destroys an alien."""
        self.explosion_sound.play()

    def play_button_click(self):
        """Plays the click sound when the Play button is pressed."""
        self.button_click_sound.play()

    def play_background_music(self):
        """Loops the background music while the game is being played."""
        self._play_music(self.bgm_file, self.bgm_volume)

    def play_game_over_music(self):
        """Loops the endgame music until Play is clicked again."""
        self._play_music(self.game_over_music_file, self.game_over_music_volume)

    def _play_music(self, music_file, volume):
        """Stops the current music and loop music_file until it is changed."""
        pygame.mixer.music.load(str(music_file))
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)