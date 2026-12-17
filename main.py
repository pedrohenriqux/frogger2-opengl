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

from src.config import COLOR_BG, TARGET_FPS, WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH
from src.obstacles import TrafficManager
from src.player import Player
from src.renderer import clear_screen, draw_scene, setup_opengl


def main() -> None:
    pygame.init()
    pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(WINDOW_TITLE)

    setup_opengl(WINDOW_WIDTH, WINDOW_HEIGHT)
    player = Player()
    traffic = TrafficManager()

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
                elif event.key in (K_UP, K_w):
                    player.move(0, -1)
                elif event.key in (K_DOWN, K_s):
                    player.move(0, 1)
                elif event.key in (K_LEFT, K_a):
                    player.move(-1, 0)
                elif event.key in (K_RIGHT, K_d):
                    player.move(1, 0)

        traffic.update(dt)

        clear_screen(COLOR_BG)
        draw_scene()
        traffic.draw()
        player.draw()

        pygame.display.flip()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()