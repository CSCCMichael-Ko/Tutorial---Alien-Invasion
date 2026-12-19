"""
Name: Michael Ko
File Name: game.stats.py
Program Name: Alien Shooter (Retro) - Track #2
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 11/29/2026
Purpose: Tracks statistics for Alien Invasion (high score, etc.)
Starter Code: Based on Textbook.
Source(s) for Alien Assets: 
- https://www.vecteezy.com/vector-art/1391609-set-of-video-game-space-icons
- https://mixkit.co/free-sound-effects/space-shooter/
- https://pixabay.com/sound-effects/search/sound%20spaceship/
- https://soundcloud.com/search?q=Alien%20Game
"""

import json

class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()

        # Best score (while game is running)
        self.max_score = 0

        # High score; loaded from a file
        self.high_score = 0
        self.init_saved_scores()

    def init_saved_scores(self):
        """Loads the saved high score, or creates the file if it is missing."""
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.read_text().strip():
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.high_score = scores.get('hi_score', 0)
        else:
            self.high_score = 0
            self.save_scores()

    def save_scores(self):
        """Writes the high score to the JSON scores file."""
        scores = {
            'hi_score': self.high_score
        }
        contents = json.dumps(scores, indent=4)
        try:
            self.path.parent.mkdir(exist_ok=True)
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f'File Not Found: {e}')

    def reset_stats(self):
        """Initializes statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    def update(self, collisions):
        """Updates the score, max score, and high score after a hit."""
        self._update_score(collisions)
        self._update_max_score()
        self._update_high_score()

    def _update_score(self, collisions):
        """Adds points for every alien destroyed by a laser."""
        for aliens in collisions.values():
            self.score += self.settings.alien_points * len(aliens)

    def _update_max_score(self):
        """Keeps the best score of this session."""
        if self.score > self.max_score:
            self.max_score = self.score

    def _update_high_score(self):
        """Keeps the best score of all time."""
        if self.score > self.high_score:
            self.high_score = self.score

    def update_level(self):
        """Goes up one level."""
        self.level += 1