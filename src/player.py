"""Entidade do personagem controlável pelo jogador."""

from OpenGL.GL import glPopMatrix, glPushMatrix, glRotatef, glTranslatef

from src.config import (
    COLOR_PLAYER_BODY,
    COLOR_PLAYER_DARK,
    COLOR_PLAYER_EYE,
    COLOR_PLAYER_PUPIL,
    GOAL_ROW,
    GRID_COLS,
    PLAYER_SIZE,
    PLAYER_START_COL,
    PLAYER_START_ROW,
    START_ROW,
    TILE_SIZE,
)
from src.renderer import draw_rect

# Com o eixo Y apontando para baixo (glOrtho invertido), +90° gira no sentido horário
_DIRECTION_ANGLES: dict[str, float] = {
    "up": 0.0,
    "right": 90.0,
    "down": 180.0,
    "left": -90.0,
}


class Player:
    """Representa o sapo controlado no grid lógico do cenário."""

    def __init__(self) -> None:
        self.size: int = PLAYER_SIZE
        self.col: int = PLAYER_START_COL
        self.row: int = PLAYER_START_ROW
        self.direction: str = "up"

    def reset(self) -> None:
        """Retorna o jogador à posição e orientação iniciais."""
        self.col = PLAYER_START_COL
        self.row = PLAYER_START_ROW
        self.direction = "up"

    @property
    def center_x(self) -> float:
        return self.col * TILE_SIZE + TILE_SIZE / 2.0

    @property
    def center_y(self) -> float:
        return self.row * TILE_SIZE + TILE_SIZE / 2.0

    def get_rect(self) -> tuple[float, float, float, float]:
        """Retorna a caixa delimitadora (x, y, largura, altura) para colisões AABB."""
        half = self.size / 2.0
        return (self.center_x - half, self.center_y - half, float(self.size), float(self.size))

    def move(self, dcol: int, drow: int) -> bool:
        """Move o jogador uma célula no grid, respeitando as bordas jogáveis."""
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
        self.col = new_col
        self.row = new_row
        return moved

    def draw(self) -> None:
        """Renderiza o personagem usando translação e rotação no espaço local."""
        glPushMatrix()
        glTranslatef(self.center_x, self.center_y, 0.0)
        glRotatef(_DIRECTION_ANGLES[self.direction], 0.0, 0.0, 1.0)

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