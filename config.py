# config.py
# Цвета (пастельная гамма)
PASTEL_PINK = (255, 209, 220)
PASTEL_MINT = (190, 235, 210)
PASTEL_LAVENDER = (210, 190, 235)
PASTEL_PEACH = (255, 218, 185)
PASTEL_BLUE = (180, 210, 240)
PASTEL_YELLOW = (245, 235, 180)
BG_COLOR = (245, 240, 235)  # тёплый кремовый
GRID_COLOR = (232, 225, 220)  # еле видная сетка

# Размеры
CELL_SIZE = 30
GRID_WIDTH = 30   # клеток по горизонтали
GRID_HEIGHT = 25  # клеток по вертикали

# Вычисляем окно
WINDOW_WIDTH = GRID_WIDTH * CELL_SIZE
WINDOW_HEIGHT = GRID_HEIGHT * CELL_SIZE

# Скорости (обновлений в секунду)
FPS = 1  # базово, потом змея будет ускоряться