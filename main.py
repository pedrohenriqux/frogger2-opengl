"""Ponto de entrada da aplicação Frogger Paraguaio."""

import sys

import pygame
from pygame.locals import (
    DOUBLEBUF,
    K_DOWN,
    K_ESCAPE,
    K_LEFT,
    K_RIGHT,
    K_UP,
    K_a,
    K_d,
    K_s,
    K_w,
    KEYDOWN,
    OPENGL,
    QUIT,
)

from src.collision import check_vehicle_collision, has_reached_goal
from src.config import COLOR_BG, TARGET_FPS, WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH
from src.obstacles import TrafficManager
from src.player import Player
from src.renderer import clear_screen, draw_scene, setup_opengl

FEEDBACK_DURATION: float = 0.35


def _update_caption(goals: int, collisions: int) -> None:
    """Exibe temporariamente os contadores de teste junto ao título da janela."""
    pygame.display.set_caption(f"{WINDOW_TITLE} — Chegadas: {goals} | Colisões: {collisions}")


def main() -> None:
    pygame.init()
    pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), DOUBLEBUF | OPENGL)
    _update_caption(0, 0)

    setup_opengl(WINDOW_WIDTH, WINDOW_HEIGHT)
    player = Player()
    traffic = TrafficManager()

    collision_count = 0
    goal_count = 0
    reset_timer = 0.0
    reset_kind = ""

    clock = pygame.time.Clock()
    running = True

    while running:
        # Limita dt para evitar saltos grandes caso a janela fique pausada ou arrastada
        dt = min(clock.tick(TARGET_FPS) / 1000.0, 0.05)

        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
                elif reset_timer <= 0.0:
                    if event.key in (K_UP, K_w):
                        player.move(0, -1)
                    elif event.key in (K_DOWN, K_s):
                        player.move(0, 1)
                    elif event.key in (K_LEFT, K_a):
                        player.move(-1, 0)
                    elif event.key in (K_RIGHT, K_d):
                        player.move(1, 0)

        if reset_timer > 0.0:
            reset_timer -= dt
            if reset_timer <= 0.0:
                player.reset()
                reset_kind = ""
        else:
            traffic.update(dt)

            if check_vehicle_collision(player, traffic.vehicles):
                collision_count += 1
                reset_timer = FEEDBACK_DURATION
                reset_kind = "hit"
                _update_caption(goal_count, collision_count)
                print(
                    f"[COLISÃO #{collision_count}] "
                    f"Impacto na linha {player.row}, coluna {player.col}"
                )
            elif has_reached_goal(player):
                goal_count += 1
                reset_timer = FEEDBACK_DURATION
                reset_kind = "goal"
                _update_caption(goal_count, collision_count)
                print(f"[CHEGADA #{goal_count}] Travessia concluída na coluna {player.col}")

        clear_screen(COLOR_BG)
        draw_scene()
        traffic.draw()

        if reset_kind == "hit":
            if int(reset_timer * 18) % 2 == 0:
                player.draw()
        else:
            player.draw()

        pygame.display.flip()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()