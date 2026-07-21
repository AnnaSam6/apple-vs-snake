# classes/food.py
import pygame
import random
from config import CELL_SIZE, GRID_WIDTH, GRID_HEIGHT


class Food:
    def __init__(self):
        self.color = (235, 220, 160)  # пастельный жёлтый
        self.spawn()

    def spawn(self, avoid_positions=None):
        """Появление в случайном месте, не занятом другими объектами"""
        if avoid_positions is None:
            avoid_positions = []

        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in avoid_positions:
                self.x = x
                self.y = y
                break

    def draw(self, screen):
        rect = pygame.Rect(
            self.x * CELL_SIZE + 3,
            self.y * CELL_SIZE + 3,
            CELL_SIZE - 6,
            CELL_SIZE - 6
        )
        pygame.draw.rect(screen, self.color, rect, border_radius=2)