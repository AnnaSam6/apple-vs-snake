# game.py
import json
import pygame
import sys
import os
from config import *
from classes.apple import Apple
from classes.snake import Snake
from classes.food import Food


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()  # Инициализация звука

        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Apple vs Snake")
        self.clock = pygame.time.Clock()
        self.animation_offset = 0
        self.moving = False

        # Загружаем звуки
        self.load_sounds()

        # Загружаем рекорд
        self.highscore = self.load_highscore()
        print(f"Текущий рекорд: {self.highscore} секунд")

        # Создаём объекты игры
        self.game_over = False
        self.apple = Apple()
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.score_timer = 0

        # Проверяем, чтобы змея не на яблоке
        while self.snake.body[0] == (self.apple.x, self.apple.y):
            self.snake = Snake()

        # Размещаем еду
        self.food.spawn(avoid_positions=self.snake.body + [(self.apple.x, self.apple.y)])

        # Запускаем музыку
        pygame.mixer.music.play(-1)

        print(f"=== НОВАЯ ИГРА ===")
        print(f"Яблоко: ({self.apple.x}, {self.apple.y})")
        print(f"Змея голова: {self.snake.body[0]}")
        print(f"Еда: ({self.food.x}, {self.food.y})")

    def load_sounds(self):
        """Загружает звуковые эффекты и музыку"""
        # Фоновая музыка
        try:
            pygame.mixer.music.load("assets/sounds/background.mp3")
            pygame.mixer.music.set_volume(0.3)  # Громкость 30%
            print("🎵 Музыка загружена")
        except:
            print("⚠️ Фоновая музыка не найдена (assets/sounds/background.mp3)")

        # Звук поедания
        try:
            self.eat_sound = pygame.mixer.Sound("assets/sounds/eat.wav")
            self.eat_sound.set_volume(0.5)
            print("🔊 Звук поедания загружен")
        except:
            self.eat_sound = None
            print("⚠️ Звук поедания не найден")

        # Звук Game Over
        try:
            self.game_over_sound = pygame.mixer.Sound("assets/sounds/game_over.wav")
            self.game_over_sound.set_volume(0.7)
            print("🔊 Звук Game Over загружен")
        except:
            self.game_over_sound = None
            print("⚠️ Звук Game Over не найден")

    def restart(self):
        """Перезапуск игры - создаём всё заново"""
        # Останавливаем старую музыку, если игра была окончена
        if self.game_over:
            pygame.mixer.music.play(-1)

        self.apple = Apple()
        self.snake = Snake()
        self.food = Food()

        # Убедимся, что змея не на яблоке
        while self.snake.body[0] == (self.apple.x, self.apple.y):
            self.snake = Snake()

        # Размещаем еду
        self.food.spawn(avoid_positions=self.snake.body + [(self.apple.x, self.apple.y)])

        # Сбрасываем счёт
        self.score = 0
        self.game_over = False
        self.score_timer = 0

        print(f"=== НОВАЯ ИГРА ===")
        print(f"Яблоко: ({self.apple.x}, {self.apple.y})")
        print(f"Змея голова: {self.snake.body[0]}")
        print(f"Еда: ({self.food.x}, {self.food.y})")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Управление яблоком (только если игра не окончена)
            if event.type == pygame.KEYDOWN and not self.game_over:
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    self.apple.move(0, -1, self.snake.body)
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    self.apple.move(0, 1, self.snake.body)
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.apple.move(-1, 0, self.snake.body)
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.apple.move(1, 0, self.snake.body)

            # Рестарт по R (работает всегда)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                print("=== РЕСТАРТ ===")
                self.restart()

    def update(self):
        if self.game_over:
            return

        # 1. Двигаем змею к цели
        apple_pos = (self.apple.x, self.apple.y)
        food_pos = (self.food.x, self.food.y)

        head = self.snake.body[0]
        dist_apple = abs(apple_pos[0] - head[0]) + abs(apple_pos[1] - head[1])
        dist_food = abs(food_pos[0] - head[0]) + abs(food_pos[1] - head[1])

        if dist_food < dist_apple:
            self.snake.move_towards(food_pos[0], food_pos[1])
        else:
            self.snake.move_towards(apple_pos[0], apple_pos[1])

        # 2. Проверка: змея съела яблоко?
        if self.snake.body[0] == apple_pos:
            print("ЗМЕЯ СЪЕЛА ЯБЛОКО! Game Over")
            # Воспроизводим звук Game Over
            if self.game_over_sound:
                self.game_over_sound.play()
            # Останавливаем музыку
            pygame.mixer.music.stop()
            # Сохраняем рекорд
            if self.score > self.highscore:
                self.highscore = self.score
                self.save_highscore(self.highscore)
                print(f"🎉 НОВЫЙ РЕКОРД! {self.highscore} секунд!")
            else:
                print(f"Рекорд: {self.highscore} секунд")
            self.game_over = True
            return

        # 3. Проверка: змея съела еду?
        if self.snake.body[0] == food_pos:
            print("ЗМЕЯ СЪЕЛА ЕДУ! +2 сегмента")
            # Воспроизводим звук поедания
            if self.eat_sound:
                self.eat_sound.play()
            self.snake.grow(2)
            self.snake.speed_multiplier += 0.05
            self.food.spawn(avoid_positions=self.snake.body + [(self.apple.x, self.apple.y)])

        # 3.5. Змея постоянно растёт (каждые 5 секунд +1 сегмент)
        if self.score_timer % (FPS * 5) == 0 and self.score_timer > 0:
            self.snake.grow(1)
            print(f"Змея выросла! Теперь длина: {len(self.snake.body)}")

        # 4. Проверка на самопоедание
        if len(self.snake.body) > 4 and self.snake.check_self_collision():
            print("ЗМЕЯ ВРЕЗАЛАСЬ В СЕБЯ! Game Over")
            # Воспроизводим звук Game Over
            if self.game_over_sound:
                self.game_over_sound.play()
            # Останавливаем музыку
            pygame.mixer.music.stop()
            # Сохраняем рекорд
            if self.score > self.highscore:
                self.highscore = self.score
                self.save_highscore(self.highscore)
                print(f"🎉 НОВЫЙ РЕКОРД! {self.highscore} секунд!")
            self.game_over = True
            return

        # 5. Счётчик времени
        self.score_timer += 1
        if self.score_timer >= FPS:
            self.score += 1
            self.score_timer = 0

    def draw(self):
        self.screen.fill(BG_COLOR)

        # Сетка
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (WINDOW_WIDTH, y))

        # Отрисовка объектов
        self.apple.draw(self.screen)
        self.snake.draw(self.screen)
        self.food.draw(self.screen)

        # Интерфейс
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Время: {self.score}с", True, (120, 110, 140))
        self.screen.blit(score_text, (10, 10))

        speed_text = font.render(f"Скорость: {self.snake.speed_multiplier:.1f}x", True, (120, 110, 140))
        self.screen.blit(speed_text, (10, 50))

        # Длина змеи
        length_text = font.render(f"Длина: {len(self.snake.body)}", True, (120, 110, 140))
        self.screen.blit(length_text, (10, 90))

        # Рекорд в интерфейсе
        highscore_text = font.render(f"🏆 Рекорд: {self.highscore}с", True, (120, 110, 140))
        self.screen.blit(highscore_text, (WINDOW_WIDTH - 200, 10))

        # Game Over
        if self.game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
            overlay.set_alpha(180)
            overlay.fill((240, 230, 220))
            self.screen.blit(overlay, (0, 0))

            font_big = pygame.font.Font(None, 72)
            go_text = font_big.render("GAME OVER", True, (180, 100, 100))
            self.screen.blit(go_text, (WINDOW_WIDTH // 2 - 180, WINDOW_HEIGHT // 2 - 80))

            score_text_go = font.render(f"Ты прожил: {self.score} секунд", True, (100, 90, 110))
            self.screen.blit(score_text_go, (WINDOW_WIDTH // 2 - 120, WINDOW_HEIGHT // 2))

            restart_text = font.render("Нажми R для рестарта", True, (100, 90, 110))
            self.screen.blit(restart_text, (WINDOW_WIDTH // 2 - 130, WINDOW_HEIGHT // 2 + 50))

            # Рекорд на экране Game Over
            highscore_text_go = font.render(f"🏆 Рекорд: {self.highscore} секунд", True, (100, 90, 110))
            self.screen.blit(highscore_text_go, (WINDOW_WIDTH // 2 - 130, WINDOW_HEIGHT // 2 + 100))

        pygame.display.flip()

    def load_highscore(self):
        """Загружает рекорд из файла"""
        try:
            with open("highscore.json", "r") as f:
                data = json.load(f)
                return data.get("highscore", 0)
        except:
            return 0

    def save_highscore(self, score):
        """Сохраняет рекорд в файл"""
        try:
            with open("highscore.json", "w") as f:
                json.dump({"highscore": score}, f)
        except:
            pass

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS * self.snake.speed_multiplier)