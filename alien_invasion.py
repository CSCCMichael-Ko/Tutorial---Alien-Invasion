"""
Name: Michael Ko
File Name: alien_invasion.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 11/15/2026 (11/29/2026)
Purpose: Main game file. Sets up the window, custom background, ship, aliens, laser sound. Runs the game loop.
- Some code has been isolated (Code Isolation) for Milestone #1. 
Starter Code: Used the textbook as well as outside sources (websites) to learn more abot topics covered in textbook. 
- Watched Video(s) in Blackboard under Chapter 12: Alien Invasion Tutorials
- Based on the Chapter 14 videos located in Unit 8 on Blackboard
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from hud import HUD
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from bullet import Bullet
from arsenal import Arsenal
from alien_fleet import AlienFleet

class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Shooter (Retro) - Track #2")

        # Loading the background image and putting it to the screen
        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg,
            (self.settings.screen_width, self.settings.screen_height)
            )

        # Create an instance to store game statistics, and creating a HUD
        self.stats = GameStats(self)
        self.hud = HUD(self)

        self.ship = Ship(self)
        self.arsenal = Arsenal(self)

        # Laser sound
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound_file)
        self.laser_sound.set_volume(0.5)

        # Explosion sound
        self.explosion_sound = pygame.mixer.Sound(self.settings.explosion_sound_file)
        self.explosion_sound.set_volume(self.settings.explosion_volume)

        # Button click sound
        self.button_click_sound = pygame.mixer.Sound(
            self.settings.button_click_file)
        self.button_click_sound.set_volume(self.settings.button_click_volume)

        self.fleet = AlienFleet(self)
        self.aliens = self.fleet.aliens

        self.fleet.create_fleet()

        # Start Alien Invasion in an False state
        self.game_active = False

        # Make the Play Button
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self.arsenal.update_arsenal()
                self._check_bullet_alien_collisions()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit_game()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            # Button click sound
            self.button_click_sound.play()

            # Reset the game settings
            self.settings.initialize_dynamic_settings()

            # Reset the game statistics
            self.stats.reset_stats()
            self.hud.update_scores()
            self.hud.update_level()
            self.game_active = True

            # Get rid of any remaining bullets and aliens
            self.arsenal.arsenal.empty()
            self.aliens.empty()

            # Create a new fleet and center the ship
            self.fleet.create_fleet()
            self.ship.center_ship()

            # Hide the mouse cursor
            pygame.mouse.set_visible(False)

            # Continuous background music while the game is played
            self._play_music(self.settings.bgm_file, self.settings.bgm_volume)

    def _play_music(self, music_file, volume):
        """Stops the current music and loops music_file until changed."""
        pygame.mixer.music.load(str(music_file))
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)

    def _quit_game(self):
        """Saves the high score, then close the game."""
        self.stats.save_scores()
        pygame.quit()
        sys.exit()

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_q:
            self._quit_game()
        elif not self.game_active:
            return
        elif event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            if self.arsenal.fire_bullets():
                self.laser_sound.play()
                self.laser_sound.fadeout(250)

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_bullet_alien_collisions(self):
        """Respond to bullet-alien collisions."""
        # Remove any bullets and aliens that have collided.
        collisions = pygame.sprite.groupcollide(self.arsenal.arsenal, self.aliens, True, True)

        if collisions:
            self.explosion_sound.play()
            self.stats.update(collisions)
            self.hud.update_scores()

        if not self.aliens:
            # Destroy existing bullets and create new fleet.
            self.arsenal.arsenal.empty()
            self.fleet.create_fleet()
            self.settings.increase_speed()

            # Increase level.
            self.stats.update_level()
            self.hud.update_level()

    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""
        if self.stats.ships_left > 0:
            # Decrement ships_left, and update scoreboard.
            self.stats.ships_left -= 1

            # Get rid of any remaining bullets and aliens.
            self.arsenal.arsenal.empty()
            self.aliens.empty()

            # Create a new fleet and centers the ship.
            self.fleet.create_fleet()
            self.ship.center_ship()

            # Pause.
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)
            self.ship.moving_right = False
            self.ship.moving_left = False
            self.stats.save_scores()
            self._play_music(self.settings.game_over_music_file, self.settings.game_over_music_volume)

    def _update_aliens(self):
        """Check if the fleet is at an edge, then update positions."""
        self.fleet.update()

        # Look for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        # Look for aliens hitting the bottom of the screen.
        self._check_aliens_bottom()

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.blit(self.bg, (0, 0))
        self.arsenal.draw()
        self.ship.blitme()
        self.aliens.draw(self.screen)

        # Draws the HUD (scores, level, and lives).
        self.hud.draw()

        # Draw the play button if the game is inactive.
        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Treat this the same as if the ship got hit.
                self._ship_hit()
                break

if __name__ == '__main__':
    # Make a game instance, and run the game.
    ai = AlienInvasion()
    ai.run_game()