# classes/snake.py
import pygame
import random
from config import CELL_SIZE, GRID_WIDTH, GRID_HEIGHT


class Snake:
    def __init__(self):
        # Начинаем с 2 сегментов в случайном месте
        start_x = random.randint(5, GRID_WIDTH - 5)
        start_y = random.randint(5, GRID_HEIGHT - 5)
        self.body = [(start_x, start_y), (start_x - 1, start_y)]
        self.color = (160, 210, 160)
        self.growth_pending = 0
        self.speed_multiplier = 1.0

    def move_towards(self, target_x, target_y):
        """Умный ИИ: двигаемся к цели, но избегаем столкновений"""
        head_x, head_y = self.body[0]

        # Все возможные направления
        all_directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # вверх, вниз, влево, вправо

        # Проверяем, безопасно ли направление
        def is_safe(dx, dy):
            new_head = (head_x + dx, head_y + dy)

            # Телепортация через границы
            if new_head[0] < 0:
                new_head = (GRID_WIDTH - 1, new_head[1])
            elif new_head[0] >= GRID_WIDTH:
                new_head = (0, new_head[1])
            if new_head[1] < 0:
                new_head = (new_head[0], GRID_HEIGHT - 1)
            elif new_head[1] >= GRID_HEIGHT:
                new_head = (new_head[0], 0)

            # Не врезаемся в тело (кроме хвоста, который уйдёт)
            if len(self.body) > 1 and new_head in self.body[:-1]:
                return False

            return True

        # Выбираем безопасные направления
        safe_directions = [d for d in all_directions if is_safe(d[0], d[1])]

        # Если нет безопасных направлений — змея зажата, двигаемся куда угодно
        if not safe_directions:
            safe_directions = all_directions

        # Сортируем безопасные направления по близости к цели
        def distance_to_target(dx, dy):
            new_head = (head_x + dx, head_y + dy)
            # Телепортация через границы
            if new_head[0] < 0:
                new_head = (GRID_WIDTH - 1, new_head[1])
            elif new_head[0] >= GRID_WIDTH:
                new_head = (0, new_head[1])
            if new_head[1] < 0:
                new_head = (new_head[0], GRID_HEIGHT - 1)
            elif new_head[1] >= GRID_HEIGHT:
                new_head = (new_head[0], 0)
            return abs(new_head[0] - target_x) + abs(new_head[1] - target_y)

        safe_directions.sort(key=lambda d: distance_to_target(d[0], d[1]))

        # Выбираем лучшее направление
        best_dx, best_dy = safe_directions[0]

        # Двигаемся
        new_head = (head_x + best_dx, head_y + best_dy)

        # Телепортация через границы
        if new_head[0] < 0:
            new_head = (GRID_WIDTH - 1, new_head[1])
        elif new_head[0] >= GRID_WIDTH:
            new_head = (0, new_head[1])
        if new_head[1] < 0:
            new_head = (new_head[0], GRID_HEIGHT - 1)
        elif new_head[1] >= GRID_HEIGHT:
            new_head = (new_head[0], 0)

        # Вставляем новую голову
        self.body.insert(0, new_head)

        # Если есть рост — не удаляем хвост
        if self.growth_pending > 0:
            self.growth_pending -= 1
        else:
            self.body.pop()

    def grow(self, amount=1):
        self.growth_pending += amount

    def check_self_collision(self):
        """Проверка, не врезалась ли змея в себя (игнорируем хвост)"""
        if len(self.body) > 2:
            # Игнорируем последний сегмент (хвост), потому что он исчезнет
            return self.body[0] in self.body[1:-1]
        return False

    def draw(self, screen):
        import math

        # Определяем направление движения головы
        if len(self.body) > 1:
            head_dx = self.body[0][0] - self.body[1][0]
            head_dy = self.body[0][1] - self.body[1][1]
        else:
            head_dx, head_dy = 1, 0  # по умолчанию вправо

        # Рисуем тело (от хвоста к голове)
        for i in range(len(self.body) - 1, -1, -1):
            x, y = self.body[i]
            px = x * CELL_SIZE + CELL_SIZE // 2
            py = y * CELL_SIZE + CELL_SIZE // 2
            radius = CELL_SIZE // 2 - 2

            # Цвет сегмента (градиент от хвоста к голове)
            progress = 1 - (i / len(self.body))
            green = int(130 + 90 * progress)
            red = int(120 - 60 * progress)
            blue = int(100 + 20 * progress)

            if i == 0:
                # Голова (зелёная, круглая)
                pygame.draw.circle(screen, (80, 220, 80), (px, py), radius + 2)

                # Глаза
                eye_color = (255, 255, 255)
                pupil_color = (0, 0, 0)
                # Глаза смещены в зависимости от направления
                if head_dx == 0 and head_dy == -1:  # вверх
                    pygame.draw.circle(screen, eye_color, (px - 5, py - 5), 5)
                    pygame.draw.circle(screen, eye_color, (px + 5, py - 5), 5)
                    pygame.draw.circle(screen, pupil_color, (px - 5, py - 5), 2)
                    pygame.draw.circle(screen, pupil_color, (px + 5, py - 5), 2)
                elif head_dx == 0 and head_dy == 1:  # вниз
                    pygame.draw.circle(screen, eye_color, (px - 5, py + 5), 5)
                    pygame.draw.circle(screen, eye_color, (px + 5, py + 5), 5)
                    pygame.draw.circle(screen, pupil_color, (px - 5, py + 5), 2)
                    pygame.draw.circle(screen, pupil_color, (px + 5, py + 5), 2)
                elif head_dx == -1 and head_dy == 0:  # влево
                    pygame.draw.circle(screen, eye_color, (px - 5, py - 5), 5)
                    pygame.draw.circle(screen, eye_color, (px - 5, py + 5), 5)
                    pygame.draw.circle(screen, pupil_color, (px - 5, py - 5), 2)
                    pygame.draw.circle(screen, pupil_color, (px - 5, py + 5), 2)
                elif head_dx == 1 and head_dy == 0:  # вправо
                    pygame.draw.circle(screen, eye_color, (px + 5, py - 5), 5)
                    pygame.draw.circle(screen, eye_color, (px + 5, py + 5), 5)
                    pygame.draw.circle(screen, pupil_color, (px + 5, py - 5), 2)
                    pygame.draw.circle(screen, pupil_color, (px + 5, py + 5), 2)
                else:  # по умолчанию
                    pygame.draw.circle(screen, eye_color, (px - 5, py - 5), 5)
                    pygame.draw.circle(screen, eye_color, (px + 5, py - 5), 5)
                    pygame.draw.circle(screen, pupil_color, (px - 5, py - 5), 2)
                    pygame.draw.circle(screen, pupil_color, (px + 5, py - 5), 2)

                # Язык (поворачивается по направлению движения)
                tongue_length = 10
                if head_dx == 0 and head_dy == -1:  # вверх
                    pygame.draw.line(screen, (255, 50, 50), (px, py - radius + 2), (px, py - radius - tongue_length), 2)
                    pygame.draw.line(screen, (255, 50, 50), (px, py - radius - tongue_length),
                                     (px - 4, py - radius - tongue_length - 4), 1)
                    pygame.draw.line(screen, (255, 50, 50), (px, py - radius - tongue_length),
                                     (px + 4, py - radius - tongue_length - 4), 1)
                elif head_dx == 0 and head_dy == 1:  # вниз
                    pygame.draw.line(screen, (255, 50, 50), (px, py + radius - 2), (px, py + radius + tongue_length), 2)
                    pygame.draw.line(screen, (255, 50, 50), (px, py + radius + tongue_length),
                                     (px - 4, py + radius + tongue_length + 4), 1)
                    pygame.draw.line(screen, (255, 50, 50), (px, py + radius + tongue_length),
                                     (px + 4, py + radius + tongue_length + 4), 1)
                elif head_dx == -1 and head_dy == 0:  # влево
                    pygame.draw.line(screen, (255, 50, 50), (px - radius + 2, py), (px - radius - tongue_length, py), 2)
                    pygame.draw.line(screen, (255, 50, 50), (px - radius - tongue_length, py),
                                     (px - radius - tongue_length - 4, py - 4), 1)
                    pygame.draw.line(screen, (255, 50, 50), (px - radius - tongue_length, py),
                                     (px - radius - tongue_length - 4, py + 4), 1)
                elif head_dx == 1 and head_dy == 0:  # вправо
                    pygame.draw.line(screen, (255, 50, 50), (px + radius - 2, py), (px + radius + tongue_length, py), 2)
                    pygame.draw.line(screen, (255, 50, 50), (px + radius + tongue_length, py),
                                     (px + radius + tongue_length + 4, py - 4), 1)
                    pygame.draw.line(screen, (255, 50, 50), (px + radius + tongue_length, py),
                                     (px + radius + tongue_length + 4, py + 4), 1)
            else:
                # Тело — овальные сегменты
                color = (red, green, blue)
                rect = pygame.Rect(
                    x * CELL_SIZE + 2,
                    y * CELL_SIZE + 2,
                    CELL_SIZE - 4,
                    CELL_SIZE - 4
                )
                pygame.draw.ellipse(screen, color, rect)

                # Чешуя (узор)
                if i % 2 == 0:
                    pygame.draw.ellipse(screen, (red + 20, green + 10, blue + 20),
                                        (x * CELL_SIZE + 6, y * CELL_SIZE + 6,
                                         CELL_SIZE - 12, CELL_SIZE - 12), 1)