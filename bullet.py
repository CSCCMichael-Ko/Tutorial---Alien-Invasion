"""
Name: Michael Ko
File Name: bullet.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 11/15/2026 (11/29/2026)
Purpose: Defines the Bullet class, custom laser image that travels up the screen
Starter Code: Based on the Textbook
- Watched Video(s) in Blackboard under Chapter 12: Alien Invasion Tutorials
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, ai_game):
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Loading laser image and scaling it 
        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.bullet_width, self.settings.bullet_height))

        # Laser starts at the top of the spaceship.
        self.rect = self.image.get_rect()
        self.rect.midtop = ai_game.ship.rect.midtop

        # Store the bullet's position as a float.
        self.y = float(self.rect.y)

    def update(self):
        """Move the bullet up the screen."""
        # Update the exact position of the bullet.
        self.y -= self.settings.bullet_speed
        # Update the rect position.
        self.rect.y = self.y

    def draw_bullet(self):
        """Draw the bullet to the screen."""
        self.screen.blit(self.image, self.rect)