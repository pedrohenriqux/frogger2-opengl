"""Detecção de colisões AABB e verificação da zona de chegada."""

from src.config import GOAL_ROW, PLAYER_HITBOX_PADDING
from src.obstacles import Vehicle
from src.player import Player

Rect = tuple[float, float, float, float]


def shrink_rect(rect: Rect, padding: float) -> Rect:
    """Reduz um retângulo nas quatro bordas para tornar a colisão mais justa."""
    x, y, width, height = rect
    new_width = max(0.0, width - 2.0 * padding)
    new_height = max(0.0, height - 2.0 * padding)
    return (x + padding, y + padding, new_width, new_height)


def rects_overlap(rect_a: Rect, rect_b: Rect) -> bool:
    """Verifica sobreposição entre dois retângulos alinhados aos eixos (AABB)."""
    ax, ay, aw, ah = rect_a
    bx, by, bw, bh = rect_b
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


def check_vehicle_collision(
    player: Player,
    vehicles: list[Vehicle],
    padding: float = PLAYER_HITBOX_PADDING,
) -> bool:
    """Retorna True se a hitbox do jogador colidir com qualquer veículo."""
    player_hitbox = shrink_rect(player.get_rect(), padding)
    for vehicle in vehicles:
        if rects_overlap(player_hitbox, vehicle.get_rect()):
            return True
    return False


def has_reached_goal(player: Player) -> bool:
    """Retorna True quando o jogador alcança a linha de chegada."""
    return player.row == GOAL_ROW