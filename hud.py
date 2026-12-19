"""
Name: Michael Ko
File Name: hud.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 12/13/2026
Purpose: Tracks scores, levels, and lives on the screen for the Alien Invasion Game (high score, etc.)
Starter Code: 
- Based on the Chapter 14 videos located in Unit 8 on Blackboard
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

import pygame.font

class HUD:
    """A class that draws scores, levels, and lives on the screen."""

    def __init__(self, ai_game):
        """Sets up the font and renders HUD elements."""
        self.ai_game = ai_game
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.boundaries = ai_game.screen.get_rect()
        self.stats = ai_game.stats
        self.font = pygame.font.Font(self.settings.font_file, self.settings.HUD_font_size)
        self.padding = 20
        self.update_scores()
        self._setup_life_image()
        self.update_level()

    def _setup_life_image(self):
        """Loads the ship image and shrinks it into a life icon."""
        self.life_image = pygame.image.load(self.settings.ship_file)
        icon_h = self.settings.life_icon_h
        icon_w = int(self.life_image.get_width() * icon_h / self.life_image.get_height())
        self.life_image = pygame.transform.scale(self.life_image, (icon_w, icon_h))
        self.life_rect = self.life_image.get_rect()

    def update_scores(self):
        """Re-renders the max score, score, and high score."""
        self._update_max_score()
        self._update_score()
        self._update_high_score()

    def _update_score(self):
        """Renders the current score below the max score."""
        score_str = f'Score: {self.stats.score:,.0f}'
        self.score_image = self.font.render(score_str, True, self.settings.text_color, None)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.max_score_rect.bottom + self.padding

    def _update_max_score(self):
        """Renders the best score of the current game at the top right."""
        max_score_str = f'Max-Score: {self.stats.max_score:,.0f}'
        self.max_score_image = self.font.render(
            max_score_str, True, self.settings.text_color, None)
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding

    def _update_high_score(self):
        """Renders the all-time high score at the top center."""
        high_score_str = f'Hi-Score: {self.stats.high_score:,.0f}'
        self.high_score_image = self.font.render(high_score_str, True, self.settings.text_color, None)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_level(self):
        """Renders the level below the life icons."""
        level_str = f'Level: {self.stats.level:,.0f}'
        self.level_image = self.font.render(level_str, True, self.settings.text_color, None)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.padding
        self.level_rect.top = (self.padding + self.life_rect.height + self.padding)

    def _draw_lives(self):
        """Draws one ship icon for each ship left, at the top left."""
        current_x = self.padding
        current_y = self.padding
        for _ in range(self.stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.padding

    def draw(self):
        """Draws the scores, level, and lives to the screen."""
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self._draw_lives()