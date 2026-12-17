"""Entidade do personagem controlável pelo jogador."""

from OpenGL.GL import glPopMatrix, glPushMatrix, glRotatef, glScalef, glTranslatef

from src.config import (
    COLOR_PLAYER_BODY,
    COLOR_PLAYER_DARK,
    COLOR_PLAYER_EYE,
    COLOR_PLAYER_PUPIL,
    COLOR_SHADOW,
    GOAL_ROW,
    GRID_COLS,
    PLAYER_JUMP_DURATION,
    PLAYER_SIZE,
    PLAYER_START_COL,
    PLAYER_START_ROW,
    START_ROW,
    TILE_SIZE,
)
from src.renderer import draw_rect, draw_rect_alpha

# Com o eixo Y apontando para baixo (glOrtho invertido), +90° gira no sentido horário
_DIRECTION_ANGLES: dict[str, float] = {
    "up": 0.0,
    "right": 90.0,
    "down": 180.0,
    "left": -90.0,
}


class Player:
    """Representa o sapo controlado no grid lógico com animação suave de pulo."""

    def __init__(self) -> None:
        self.size: int = PLAYER_SIZE
        self.col: int = PLAYER_START_COL
        self.row: int = PLAYER_START_ROW
        self.direction: str = "up"
        self._start_x: float = self.center_x
        self._start_y: float = self.center_y
        self._jump_progress: float = 1.0

    def reset(self) -> None:
        """Retorna o jogador à posição, orientação e estado de animação iniciais."""
        self.col = PLAYER_START_COL
        self.row = PLAYER_START_ROW
        self.direction = "up"
        self._start_x = self.center_x
        self._start_y = self.center_y
        self._jump_progress = 1.0

    @property
    def center_x(self) -> float:
        return self.col * TILE_SIZE + TILE_SIZE / 2.0

    @property
    def center_y(self) -> float:
        return self.row * TILE_SIZE + TILE_SIZE / 2.0

    @property
    def visual_x(self) -> float:
        if self._jump_progress >= 1.0:
            return self.center_x
        return self._start_x + (self.center_x - self._start_x) * self._jump_progress

    @property
    def visual_y(self) -> float:
        if self._jump_progress >= 1.0:
            return self.center_y
        return self._start_y + (self.center_y - self._start_y) * self._jump_progress

    def get_rect(self) -> tuple[float, float, float, float]:
        """Retorna a caixa delimitadora (x, y, largura, altura) alinhada à posição exibida."""
        half = self.size / 2.0
        return (self.visual_x - half, self.visual_y - half, float(self.size), float(self.size))

    def move(self, dcol: int, drow: int) -> bool:
        """Move o jogador uma célula no grid e inicia a interpolação do pulo."""
        if drow < 0:
            self.direction = "up"
        elif drow > 0:
            self.direction = "down"
        elif dcol < 0:
            self.direction = "left"
        elif dcol > 0:
            self.direction = "right"

        new_col = max(0, min(self.col + dcol, GRID_COLS - 1))
        new_row = max(GOAL_ROW, min(self.row + drow, START_ROW))
        moved = (new_col != self.col) or (new_row != self.row)
        if moved:
            self._start_x = self.visual_x
            self._start_y = self.visual_y
            self.col = new_col
            self.row = new_row
            self._jump_progress = 0.0
        return moved

    def update(self, dt: float) -> None:
        """Avança o progresso da animação de pulo."""
        if self._jump_progress < 1.0:
            self._jump_progress = min(1.0, self._jump_progress + dt / PLAYER_JUMP_DURATION)

    def draw(self) -> None:
        """Renderiza sombra e personagem usando translação, rotação e escala do pulo."""
        vx = self.visual_x
        vy = self.visual_y
        t = self._jump_progress
        arc = 4.0 * t * (1.0 - t) if t < 1.0 else 0.0
        scale = 1.0 + 0.22 * arc
        jump_lift = 6.0 * arc
        shadow_size = 28.0 * (1.0 - 0.16 * arc)

        # Sombra projetada no chão (encolhe levemente durante o salto)
        draw_rect_alpha(
            vx - shadow_size / 2.0 + 2.0,
            vy - shadow_size / 2.0 + 4.0,
            shadow_size,
            shadow_size,
            COLOR_SHADOW,
            0.28,
        )

        glPushMatrix()
        glTranslatef(vx, vy - jump_lift, 0.0)
        glRotatef(_DIRECTION_ANGLES[self.direction], 0.0, 0.0, 1.0)
        glScalef(scale, scale, 1.0)

        # Pernas traseiras e patas dianteiras
        draw_rect(-19.0, 4.0, 7.0, 12.0, COLOR_PLAYER_DARK)
        draw_rect(12.0, 4.0, 7.0, 12.0, COLOR_PLAYER_DARK)
        draw_rect(-18.0, -11.0, 6.0, 8.0, COLOR_PLAYER_DARK)
        draw_rect(12.0, -11.0, 6.0, 8.0, COLOR_PLAYER_DARK)

        # Corpo e detalhe dorsal
        draw_rect(-12.0, -14.0, 24.0, 28.0, COLOR_PLAYER_BODY)
        draw_rect(-5.0, -4.0, 10.0, 12.0, COLOR_PLAYER_DARK)

        # Olhos voltados para -Y (topo) no espaço local
        draw_rect(-10.0, -17.0, 7.0, 7.0, COLOR_PLAYER_EYE)
        draw_rect(3.0, -17.0, 7.0, 7.0, COLOR_PLAYER_EYE)
        draw_rect(-8.0, -16.0, 3.0, 3.0, COLOR_PLAYER_PUPIL)
        draw_rect(5.0, -16.0, 3.0, 3.0, COLOR_PLAYER_PUPIL)

        glPopMatrix()