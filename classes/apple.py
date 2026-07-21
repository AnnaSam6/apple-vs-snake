# classes/apple.py
import pygame
from config import CELL_SIZE, GRID_WIDTH, GRID_HEIGHT


class Apple:
    def __init__(self):
        # Старт в центре
        self.x = GRID_WIDTH // 2
        self.y = GRID_HEIGHT // 2
        self.color = (255, 150, 150)  # пастельный красный

    def move(self, dx, dy, snake_body=None):
        """Двигаем яблоко, но не даём зайти на змею"""
        new_x = self.x + dx
        new_y = self.y + dy

        # Не даём выйти за границы
        if not (0 <= new_x < GRID_WIDTH and 0 <= new_y < GRID_HEIGHT):
            return

        # Проверяем, не занято ли место змеёй
        if snake_body and (new_x, new_y) in snake_body:
            return  # Не двигаемся на змею

        self.x = new_x
        self.y = new_y

    def draw(self, screen):
        import pygame
        # Яблоко (красное с бликом)
        x = self.x * CELL_SIZE + CELL_SIZE // 2
        y = self.y * CELL_SIZE + CELL_SIZE // 2
        radius = CELL_SIZE // 2 - 2

        # Тень
        pygame.draw.circle(screen, (200, 190, 180), (x + 2, y + 2), radius)

        # Само яблоко
        pygame.draw.circle(screen, (255, 80, 80), (x, y), radius)

        # Блик (светлый овал)
        pygame.draw.ellipse(screen, (255, 180, 180), (x - 6, y - 8, 8, 5))

        # Хвостик (зелёный) - длиннее
        pygame.draw.line(screen, (80, 180, 60), (x + 2, y - radius), (x + 12, y - radius - 10), 3)

        # Листочек - БОЛЬШЕ
        pygame.draw.ellipse(screen, (100, 200, 80), (x + 8, y - radius - 12, 14, 8))
        pygame.draw.ellipse(screen, (120, 210, 90), (x + 6, y - radius - 8, 10, 6))  # второй листочек