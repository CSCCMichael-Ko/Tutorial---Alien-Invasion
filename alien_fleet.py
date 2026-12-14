"""
Name: Michael Ko
File Name: alien_fleet.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 11/29/2026
Purpose: Class that creates and manages the fleet of aliens 
Starter Code: Based on Textbook. Functions within the AlienFleet class are from the main AlienInvasion class on alien.invasion.py
- Watched Video(s) in Blackboard under Chapter 12: Alien Invasion Tutorials
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

import pygame

from alien import Alien

class AlienFleet:
    """A class to create and manage the fleet of aliens."""

    def __init__(self, ai_game):
        """Stores references to the game and make an empty fleet group."""
        self.game = ai_game
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.aliens = pygame.sprite.Group()

    def create_fleet(self):
        """Creates a wedge-shaped fleet of aliens."""
        alien = Alien(self.game)
        alien_width, alien_height = alien.rect.size
        gap_x = int(alien_width * self.settings.fleet_spacing)
        gap_y = int(alien_height * self.settings.fleet_spacing)
        center_x = self.settings.screen_width // 2

        # Row 0 has 1 alien, row 1 has 3, row 2 has 5, etc.
        for row in range(self.settings.fleet_rows):
            current_y = alien_height + row * gap_y
            for column in range(-row, row + 1):
                current_x = center_x + column * gap_x - alien_width // 2
                self._create_alien(current_x, current_y)

    def _create_alien(self, x_position, y_position):
        """Create an alien and place it in the fleet."""
        new_alien = Alien(self.game)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position

        # Face the way the fleet is moving.
        if self.settings.fleet_direction < 0:
            new_alien.image = pygame.transform.flip(new_alien.image, True, False)

        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """Changing if any aliens have reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drops the entire fleet, flips the aliens, and changes direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
            alien.image = pygame.transform.flip(alien.image, True, False)
        self.settings.fleet_direction *= -1

    def update(self):
        """Checks if the fleet is at an edge, then update positions."""
        self._check_fleet_edges()
        self.aliens.update()