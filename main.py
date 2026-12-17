"""Ponto de entrada da aplicação Frogger OpenGL."""

import sys

import pygame
from pygame.locals import DOUBLEBUF, K_ESCAPE, KEYDOWN, OPENGL, QUIT

from src.config import COLOR_BG, TARGET_FPS, WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH
from src.renderer import clear_screen, draw_scene, setup_opengl


def main() -> None:
    pygame.init()
    pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(WINDOW_TITLE)

    setup_opengl(WINDOW_WIDTH, WINDOW_HEIGHT)

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN and event.key == K_ESCAPE:
                running = False

        clear_screen(COLOR_BG)
        draw_scene()

        pygame.display.flip()
        clock.tick(TARGET_FPS)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()