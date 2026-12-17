"""Funções de configuração OpenGL e renderização das primitivas 2D do cenário."""

from OpenGL.GL import (
    GL_BLEND,
    GL_COLOR_BUFFER_BIT,
    GL_LINES,
    GL_MODELVIEW,
    GL_ONE_MINUS_SRC_ALPHA,
    GL_PROJECTION,
    GL_QUADS,
    GL_SRC_ALPHA,
    glBegin,
    glBlendFunc,
    glClear,
    glClearColor,
    glColor3f,
    glEnable,
    glEnd,
    glLineWidth,
    glLoadIdentity,
    glMatrixMode,
    glOrtho,
    glVertex2f,
    glViewport,
)

from src.config import (
    COLOR_CHECK_DARK,
    COLOR_CHECK_LIGHT,
    COLOR_CURB,
    COLOR_GRASS_ALT,
    COLOR_GRASS_GOAL,
    COLOR_GRASS_GOAL_ALT,
    COLOR_GRASS_SAFE,
    COLOR_HUD,
    COLOR_HUD_BORDER,
    COLOR_LANE_LINE,
    COLOR_ROAD,
    COLOR_ROAD_ALT,
    GOAL_ROW,
    GRID_COLS,
    HUD_ROW,
    LOWER_ROAD_ROWS,
    MEDIAN_ROW,
    START_ROW,
    TILE_SIZE,
    UPPER_ROAD_ROWS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    ColorRGB,
)


def setup_opengl(width: int, height: int) -> None:
    """Configura viewport, projeção ortográfica 2D e blending."""
    glViewport(0, 0, width, height)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, width, height, 0, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)


def clear_screen(color: ColorRGB) -> None:
    """Limpa o framebuffer com a cor RGB informada."""
    glClearColor(color[0], color[1], color[2], 1.0)
    glClear(GL_COLOR_BUFFER_BIT)


def draw_rect(x: float, y: float, width: float, height: float, color: ColorRGB) -> None:
    """Desenha um retângulo sólido usando GL_QUADS."""
    glColor3f(*color)
    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)
    glEnd()


def draw_dashed_horizontal_line(
    y: float,
    color: ColorRGB,
    dash_length: float = 24.0,
    gap_length: float = 24.0,
    line_width: float = 2.0,
) -> None:
    """Desenha uma linha horizontal tracejada usando GL_LINES."""
    glColor3f(*color)
    glLineWidth(line_width)
    glBegin(GL_LINES)
    x = 0.0
    while x < WINDOW_WIDTH:
        end_x = min(x + dash_length, float(WINDOW_WIDTH))
        glVertex2f(x, y)
        glVertex2f(end_x, y)
        x += dash_length + gap_length
    glEnd()
    glLineWidth(1.0)


def _draw_safe_zone(row: int, base_color: ColorRGB, alt_color: ColorRGB) -> None:
    """Preenche uma faixa segura alternando tons por coluna para sugerir o grid."""
    y = float(row * TILE_SIZE)
    for col in range(GRID_COLS):
        color = base_color if col % 2 == 0 else alt_color
        draw_rect(float(col * TILE_SIZE), y, float(TILE_SIZE), float(TILE_SIZE), color)


def _draw_finish_pattern(row: int) -> None:
    """Desenha uma faixa quadriculada de chegada na borda inferior da zona final."""
    check_width = TILE_SIZE // 2
    check_height = 6
    check_cols = WINDOW_WIDTH // check_width
    start_y = float(row * TILE_SIZE + TILE_SIZE - 2 * check_height)

    for check_row in range(2):
        y = start_y + check_row * check_height
        for col in range(check_cols):
            color = COLOR_CHECK_LIGHT if (col + check_row) % 2 == 0 else COLOR_CHECK_DARK
            draw_rect(float(col * check_width), y, float(check_width), float(check_height), color)


def _draw_road_section(rows: tuple[int, ...]) -> None:
    """Desenha um conjunto de faixas de asfalto com tracejados e meio-fio."""
    for idx, row in enumerate(rows):
        y = float(row * TILE_SIZE)
        lane_color = COLOR_ROAD if idx % 2 == 0 else COLOR_ROAD_ALT
        draw_rect(0.0, y, float(WINDOW_WIDTH), float(TILE_SIZE), lane_color)

        if idx > 0:
            draw_dashed_horizontal_line(y, COLOR_LANE_LINE)

    # Meio-fio superior e inferior do bloco de pistas
    top_y = float(rows[0] * TILE_SIZE)
    bottom_y = float((rows[-1] + 1) * TILE_SIZE) - 3.0
    draw_rect(0.0, top_y, float(WINDOW_WIDTH), 3.0, COLOR_CURB)
    draw_rect(0.0, bottom_y, float(WINDOW_WIDTH), 3.0, COLOR_CURB)


def draw_scene() -> None:
    """Renderiza todas as faixas estáticas do cenário."""
    # Área reservada ao HUD (placar, vidas e estado)
    hud_y = float(HUD_ROW * TILE_SIZE)
    draw_rect(0.0, hud_y, float(WINDOW_WIDTH), float(TILE_SIZE), COLOR_HUD)
    draw_rect(0.0, float(TILE_SIZE - 2), float(WINDOW_WIDTH), 2.0, COLOR_HUD_BORDER)

    # Zona de chegada com linha quadriculada
    _draw_safe_zone(GOAL_ROW, COLOR_GRASS_GOAL, COLOR_GRASS_GOAL_ALT)
    _draw_finish_pattern(GOAL_ROW)

    # Bloco superior de pistas
    _draw_road_section(UPPER_ROAD_ROWS)

    # Canteiro central seguro
    _draw_safe_zone(MEDIAN_ROW, COLOR_GRASS_SAFE, COLOR_GRASS_ALT)

    # Bloco inferior de pistas
    _draw_road_section(LOWER_ROAD_ROWS)

    # Faixa inicial segura
    _draw_safe_zone(START_ROW, COLOR_GRASS_SAFE, COLOR_GRASS_ALT)