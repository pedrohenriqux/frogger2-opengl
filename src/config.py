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
PLAYER_HITBOX_PADDING: float = 4.0
PLAYER_START_COL: int = GRID_COLS // 2
PLAYER_START_ROW: int = START_ROW
PLAYER_JUMP_DURATION: float = 0.11

# Configurações dos veículos
VEHICLE_HEIGHT: int = 34

# Regras da partida
INITIAL_LIVES: int = 3
GOALS_TO_WIN: int = 3
POINTS_PER_STEP: int = 10
POINTS_PER_GOAL: int = 100
FEEDBACK_DURATION: float = 0.35
SPEED_STEP_PER_GOAL: float = 0.2

# Estados do jogo
STATE_MENU: str = "MENU"
STATE_PLAYING: str = "PLAYING"
STATE_VICTORY: str = "VICTORY"
STATE_GAME_OVER: str = "GAME_OVER"

# Paleta de cores em RGB normalizado [0.0, 1.0] para o OpenGL
COLOR_BG: ColorRGB = (0.08, 0.10, 0.13)
COLOR_HUD: ColorRGB = (0.07, 0.09, 0.12)
COLOR_HUD_BORDER: ColorRGB = (0.22, 0.27, 0.34)
COLOR_SHADOW: ColorRGB = (0.02, 0.03, 0.05)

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

COLOR_VEHICLE_RED: ColorRGB = (0.86, 0.24, 0.24)
COLOR_VEHICLE_BLUE: ColorRGB = (0.23, 0.52, 0.88)
COLOR_VEHICLE_YELLOW: ColorRGB = (0.93, 0.76, 0.19)
COLOR_VEHICLE_ORANGE: ColorRGB = (0.92, 0.47, 0.16)
COLOR_VEHICLE_PURPLE: ColorRGB = (0.60, 0.33, 0.80)
COLOR_VEHICLE_CYAN: ColorRGB = (0.17, 0.72, 0.78)
COLOR_TRUCK_CAB_AMBER: ColorRGB = (0.85, 0.58, 0.14)
COLOR_TRUCK_CAB_TEAL: ColorRGB = (0.15, 0.62, 0.58)
COLOR_TRUCK_CARGO: ColorRGB = (0.82, 0.84, 0.87)

COLOR_VEHICLE_WHEEL: ColorRGB = (0.10, 0.11, 0.13)
COLOR_VEHICLE_WINDOW: ColorRGB = (0.68, 0.85, 0.95)
COLOR_HEADLIGHT: ColorRGB = (0.99, 0.95, 0.62)
COLOR_TAILLIGHT: ColorRGB = (0.92, 0.18, 0.18)

COLOR_UI_OVERLAY: ColorRGB = (0.04, 0.06, 0.09)
COLOR_UI_PANEL: ColorRGB = (0.08, 0.11, 0.15)
COLOR_UI_TEXT: ColorRGB = (0.94, 0.96, 0.98)
COLOR_UI_MUTED: ColorRGB = (0.68, 0.73, 0.80)
COLOR_UI_ACCENT: ColorRGB = (0.96, 0.80, 0.24)
COLOR_UI_VICTORY: ColorRGB = (0.25, 0.88, 0.45)
COLOR_UI_DANGER: ColorRGB = (0.93, 0.30, 0.30)