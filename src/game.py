"""Orquestração do loop, máquina de estados, regras e renderização do jogo."""

import pygame
from pygame.locals import (
    K_DOWN,
    K_ESCAPE,
    K_KP_ENTER,
    K_LEFT,
    K_RETURN,
    K_RIGHT,
    K_SPACE,
    K_UP,
    K_a,
    K_d,
    K_r,
    K_s,
    K_w,
    KEYDOWN,
    QUIT,
)

from src.collision import check_vehicle_collision, has_reached_goal
from src.config import (
    COLOR_BG,
    FEEDBACK_DURATION,
    GOALS_TO_WIN,
    INITIAL_LIVES,
    POINTS_PER_GOAL,
    POINTS_PER_STEP,
    SPEED_STEP_PER_GOAL,
    START_ROW,
    STATE_GAME_OVER,
    STATE_MENU,
    STATE_PLAYING,
    STATE_VICTORY,
    TARGET_FPS,
)
from src.obstacles import TrafficManager
from src.player import Player
from src.renderer import clear_screen, draw_scene
from src.ui import GameUI

_MOVE_KEYS: dict[int, tuple[int, int]] = {
    K_UP: (0, -1),
    K_w: (0, -1),
    K_DOWN: (0, 1),
    K_s: (0, 1),
    K_LEFT: (-1, 0),
    K_a: (-1, 0),
    K_RIGHT: (1, 0),
    K_d: (1, 0),
}
_CONFIRM_KEYS: tuple[int, ...] = (K_RETURN, K_KP_ENTER, K_SPACE)


class Game:
    """Controla entidades, estados da partida e integração entre lógica e renderização."""

    def __init__(self) -> None:
        self.player = Player()
        self.traffic = TrafficManager()
        self.ui = GameUI()
        self.clock = pygame.time.Clock()

        self.running: bool = True
        self.state: str = STATE_MENU
        self.score: int = 0
        self.high_score: int = 0
        self.lives: int = INITIAL_LIVES
        self.goals_completed: int = 0
        self.furthest_row: int = START_ROW
        self.reset_timer: float = 0.0
        self.reset_kind: str = ""

    @property
    def speed_multiplier(self) -> float:
        """Aumenta progressivamente a velocidade do tráfego após cada travessia."""
        stage = min(self.goals_completed, GOALS_TO_WIN - 1)
        return 1.0 + stage * SPEED_STEP_PER_GOAL

    def start_new_game(self) -> None:
        """Reinicia placar, vidas, travessias, jogador e tráfego para uma nova partida."""
        self.state = STATE_PLAYING
        self.score = 0
        self.lives = INITIAL_LIVES
        self.goals_completed = 0
        self.furthest_row = START_ROW
        self.reset_timer = 0.0
        self.reset_kind = ""
        self.player.reset()
        self.traffic.reset()

    def _add_score(self, points: int) -> None:
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score

    def _reset_crossing(self) -> None:
        self.player.reset()
        self.furthest_row = START_ROW
        self.reset_kind = ""

    def handle_event(self, event: pygame.event.Event) -> None:
        """Processa entradas do usuário de acordo com o estado atual."""
        if event.type == QUIT:
            self.running = False
            return

        if event.type != KEYDOWN:
            return

        if event.key == K_ESCAPE:
            self.running = False
            return

        if self.state == STATE_MENU:
            if event.key in _CONFIRM_KEYS:
                self.start_new_game()
            return

        if self.state in (STATE_VICTORY, STATE_GAME_OVER):
            if event.key in _CONFIRM_KEYS or event.key == K_r:
                self.start_new_game()
            return

        # Estado PLAYING
        if event.key == K_r:
            self.start_new_game()
            return

        if self.reset_timer > 0.0:
            return

        delta = _MOVE_KEYS.get(event.key)
        if delta is None:
            return

        moved = self.player.move(delta[0], delta[1])
        if moved and self.player.row < self.furthest_row:
            self._add_score((self.furthest_row - self.player.row) * POINTS_PER_STEP)
            self.furthest_row = self.player.row

    def update(self, dt: float) -> None:
        """Atualiza simulação, colisões, objetivo e transições de estado."""
        if self.state == STATE_MENU:
            self.traffic.update(dt)
            return

        if self.state != STATE_PLAYING:
            return

        if self.reset_timer > 0.0:
            if self.reset_kind == "goal":
                self.player.update(dt)
            self.reset_timer -= dt
            if self.reset_timer <= 0.0:
                if self.reset_kind == "hit" and self.lives <= 0:
                    self.state = STATE_GAME_OVER
                    self.reset_kind = ""
                elif self.reset_kind == "goal" and self.goals_completed >= GOALS_TO_WIN:
                    self.state = STATE_VICTORY
                    self.reset_kind = ""
                else:
                    self._reset_crossing()
            return

        self.player.update(dt)
        self.traffic.update(dt, self.speed_multiplier)

        if check_vehicle_collision(self.player, self.traffic.vehicles):
            self.lives = max(0, self.lives - 1)
            self.reset_timer = FEEDBACK_DURATION
            self.reset_kind = "hit"
        elif has_reached_goal(self.player):
            self.goals_completed += 1
            self._add_score(POINTS_PER_GOAL)
            self.reset_timer = FEEDBACK_DURATION
            self.reset_kind = "goal"

    def render(self) -> None:
        """Renderiza cenário, entidades, HUD e a sobreposição do estado ativo."""
        clear_screen(COLOR_BG)
        draw_scene()
        self.traffic.draw()

        if self.reset_kind == "hit" and self.state == STATE_PLAYING:
            if int(self.reset_timer * 18) % 2 == 0:
                self.player.draw()
        else:
            self.player.draw()

        if self.state == STATE_MENU:
            self.ui.draw_menu_overlay()
            return

        self.ui.draw_hud(
            self.score,
            self.lives,
            self.goals_completed,
            GOALS_TO_WIN,
            self.speed_multiplier,
        )

        if self.state == STATE_VICTORY:
            self.ui.draw_victory_overlay(self.score, self.lives, self.high_score)
        elif self.state == STATE_GAME_OVER:
            self.ui.draw_game_over_overlay(
                self.score,
                self.goals_completed,
                GOALS_TO_WIN,
                self.high_score,
            )

    def run(self) -> None:
        """Executa o loop principal e libera recursos gráficos ao encerrar."""
        try:
            while self.running:
                dt = min(self.clock.tick(TARGET_FPS) / 1000.0, 0.05)
                for event in pygame.event.get():
                    self.handle_event(event)
                self.update(dt)
                self.render()
                pygame.display.flip()
        finally:
            self.ui.cleanup()