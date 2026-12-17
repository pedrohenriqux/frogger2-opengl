"""Ponto de entrada da aplicação Frogger Paraguaio."""

import sys

import pygame
from pygame.locals import DOUBLEBUF, OPENGL

from src.config import WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH
from src.game import Game
from src.renderer import setup_opengl


def main() -> None:
    pygame.init()
    pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(WINDOW_TITLE)

    setup_opengl(WINDOW_WIDTH, WINDOW_HEIGHT)

    game = Game()
    game.run()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()