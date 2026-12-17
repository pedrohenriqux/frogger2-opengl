"""Configurações globais de janela, grid, layout e paleta do jogo."""

ColorRGB = tuple[float, float, float]

# Janela e taxa de quadros
WINDOW_WIDTH: int = 800
WINDOW_HEIGHT: int = 600
WINDOW_TITLE: str = "Frogger Paraguaio (ESC para sair)"
TARGET_FPS: int = 60

# Grid lógico (16 colunas x 12 linhas de 50px)
TILE_SIZE: int = 50
GRID_COLS: int = WINDOW_WIDTH // TILE_SIZE
GRID_ROWS: int = WINDOW_HEIGHT // TILE_SIZE

# Distribuição vertical das linhas (origem y=0 no topo)
HUD_ROW: int = 0
GOAL_ROW: int = 1
UPPER_ROAD_ROWS: tuple[int, ...] = (2, 3, 4, 5)
MEDIAN_ROW: int = 6
LOWER_ROAD_ROWS: tuple[int, ...] = (7, 8, 9, 10)
START_ROW: int = 11

# Configurações do personagem
PLAYER_SIZE: int = 38
PLAYER_START_COL: int = GRID_COLS // 2
PLAYER_START_ROW: int = START_ROW

# Paleta de cores em RGB normalizado [0.0, 1.0] para o OpenGL
COLOR_BG: ColorRGB = (0.08, 0.10, 0.13)
COLOR_HUD: ColorRGB = (0.07, 0.09, 0.12)
COLOR_HUD_BORDER: ColorRGB = (0.22, 0.27, 0.34)

COLOR_GRASS_SAFE: ColorRGB = (0.16, 0.44, 0.26)
COLOR_GRASS_ALT: ColorRGB = (0.19, 0.49, 0.29)
COLOR_GRASS_GOAL: ColorRGB = (0.14, 0.56, 0.31)
COLOR_GRASS_GOAL_ALT: ColorRGB = (0.17, 0.62, 0.35)

COLOR_ROAD: ColorRGB = (0.20, 0.21, 0.24)
COLOR_ROAD_ALT: ColorRGB = (0.23, 0.24, 0.27)
COLOR_CURB: ColorRGB = (0.64, 0.67, 0.70)
COLOR_LANE_LINE: ColorRGB = (0.86, 0.87, 0.89)

COLOR_CHECK_LIGHT: ColorRGB = (0.92, 0.94, 0.95)
COLOR_CHECK_DARK: ColorRGB = (0.12, 0.14, 0.17)

COLOR_PLAYER_BODY: ColorRGB = (0.22, 0.85, 0.35)
COLOR_PLAYER_DARK: ColorRGB = (0.12, 0.56, 0.22)
COLOR_PLAYER_EYE: ColorRGB = (0.96, 0.98, 0.96)
COLOR_PLAYER_PUPIL: ColorRGB = (0.08, 0.10, 0.12)