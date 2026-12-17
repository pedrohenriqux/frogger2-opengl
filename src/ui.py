"""HUD e telas sobrepostas renderizados via texturas 2D no OpenGL."""

from dataclasses import dataclass

import pygame

from src.config import (
    COLOR_HUD_BORDER,
    COLOR_PLAYER_BODY,
    COLOR_PLAYER_DARK,
    COLOR_PLAYER_EYE,
    COLOR_UI_ACCENT,
    COLOR_UI_DANGER,
    COLOR_UI_MUTED,
    COLOR_UI_OVERLAY,
    COLOR_UI_PANEL,
    COLOR_UI_TEXT,
    COLOR_UI_VICTORY,
    GOALS_TO_WIN,
    INITIAL_LIVES,
    TILE_SIZE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    ColorRGB,
)
from src.renderer import (
    create_texture_from_rgba,
    delete_texture,
    draw_rect,
    draw_rect_alpha,
    draw_rect_outline,
    draw_textured_rect,
)

COLOR_TEXT_SHADOW: ColorRGB = (0.03, 0.04, 0.06)


@dataclass(frozen=True)
class TextTexture:
    """Metadados de um texto já rasterizado como textura OpenGL."""

    texture_id: int
    width: int
    height: int


def _to_rgb_255(color: ColorRGB) -> tuple[int, int, int]:
    return (
        int(round(color[0] * 255)),
        int(round(color[1] * 255)),
        int(round(color[2] * 255)),
    )


class GameUI:
    """Gerencia cache de fontes/texturas e desenha HUD e telas de estado."""

    def __init__(self) -> None:
        self._fonts: dict[int, pygame.font.Font] = {}
        self._textures: dict[tuple[str, int, tuple[int, int, int]], TextTexture] = {}

    def _get_font(self, size: int) -> pygame.font.Font:
        font = self._fonts.get(size)
        if font is None:
            font = pygame.font.Font(None, size)
            self._fonts[size] = font
        return font

    def _get_text_texture(self, text: str, size: int, color: ColorRGB) -> TextTexture:
        rgb_255 = _to_rgb_255(color)
        key = (text, size, rgb_255)
        entry = self._textures.get(key)
        if entry is None:
            font = self._get_font(size)
            surface = font.render(text, True, rgb_255)
            width, height = surface.get_size()
            pixels = pygame.image.tobytes(surface, "RGBA", False)
            texture_id = create_texture_from_rgba(width, height, pixels)
            entry = TextTexture(texture_id=texture_id, width=width, height=height)
            self._textures[key] = entry
        return entry

    def draw_text(
        self,
        text: str,
        x: float,
        y: float,
        size: int,
        color: ColorRGB,
        align: str = "left",
        shadow: bool = False,
    ) -> None:
        """Desenha texto centralizado verticalmente em y com alinhamento horizontal."""
        entry = self._get_text_texture(text, size, color)
        if align == "center":
            draw_x = x - entry.width / 2.0
        elif align == "right":
            draw_x = x - entry.width
        else:
            draw_x = x
        draw_y = y - entry.height / 2.0

        if shadow:
            shadow_entry = self._get_text_texture(text, size, COLOR_TEXT_SHADOW)
            draw_textured_rect(
                shadow_entry.texture_id,
                draw_x + 2.0,
                draw_y + 2.0,
                float(shadow_entry.width),
                float(shadow_entry.height),
            )

        draw_textured_rect(
            entry.texture_id,
            draw_x,
            draw_y,
            float(entry.width),
            float(entry.height),
        )

    def _draw_life_icon(self, center_x: float, center_y: float, active: bool) -> None:
        """Desenha um ícone simplificado de vida (ativo ou perdido) no HUD."""
        if not active:
            draw_rect(center_x - 8.0, center_y - 8.0, 16.0, 16.0, COLOR_HUD_BORDER)
            draw_rect(center_x - 5.0, center_y - 5.0, 10.0, 10.0, COLOR_UI_OVERLAY)
            return

        draw_rect(center_x - 9.0, center_y + 1.0, 4.0, 6.0, COLOR_PLAYER_DARK)
        draw_rect(center_x + 5.0, center_y + 1.0, 4.0, 6.0, COLOR_PLAYER_DARK)
        draw_rect(center_x - 6.0, center_y - 7.0, 12.0, 14.0, COLOR_PLAYER_BODY)
        draw_rect(center_x - 5.0, center_y - 8.0, 4.0, 4.0, COLOR_PLAYER_EYE)
        draw_rect(center_x + 1.0, center_y - 8.0, 4.0, 4.0, COLOR_PLAYER_EYE)

    def draw_hud(
        self,
        score: int,
        lives: int,
        goals: int,
        goals_to_win: int,
        speed_multiplier: float,
    ) -> None:
        """Renderiza a barra superior com pontuação, travessias, vidas, ritmo e saída."""
        center_y = TILE_SIZE / 2.0

        self.draw_text(f"PONTOS: {score:04d}", 16.0, center_y, 24, COLOR_UI_TEXT, align="left")
        self.draw_text(
            f"CHEGADAS: {goals}/{goals_to_win}",
            195.0,
            center_y,
            22,
            COLOR_UI_ACCENT,
            align="left",
        )
        self.draw_text("VIDAS:", 378.0, center_y, 22, COLOR_UI_TEXT, align="left")

        for idx in range(INITIAL_LIVES):
            self._draw_life_icon(462.0 + idx * 25.0, center_y, idx < lives)

        self.draw_text(
            f"VEL: {speed_multiplier:.1f}x",
            568.0,
            center_y,
            21,
            COLOR_UI_VICTORY if speed_multiplier > 1.0 else COLOR_UI_MUTED,
            align="left",
        )

        self.draw_text(
            "ESC: Sair",
            float(WINDOW_WIDTH - 16),
            center_y,
            20,
            COLOR_UI_MUTED,
            align="right",
        )

    def draw_menu_overlay(self) -> None:
        """Renderiza a tela inicial sobre o cenário com o tráfego ao fundo."""
        draw_rect_alpha(0.0, 0.0, float(WINDOW_WIDTH), float(WINDOW_HEIGHT), COLOR_UI_OVERLAY, 0.62)

        card_w, card_h = 540.0, 310.0
        card_x = (WINDOW_WIDTH - card_w) / 2.0
        card_y = (WINDOW_HEIGHT - card_h) / 2.0
        center_x = WINDOW_WIDTH / 2.0

        draw_rect_alpha(card_x, card_y, card_w, card_h, COLOR_UI_PANEL, 0.94)
        draw_rect_outline(card_x, card_y, card_w, card_h, COLOR_PLAYER_BODY, line_width=2.0)

        self.draw_text(
            "FROGGER PARAGUAIO",
            center_x,
            card_y + 62.0,
            46,
            COLOR_PLAYER_BODY,
            align="center",
            shadow=True,
        )
        self.draw_text(
            f"Atravesse as faixas e complete {GOALS_TO_WIN} chegadas",
            center_x,
            card_y + 112.0,
            22,
            COLOR_UI_MUTED,
            align="center",
        )
        draw_rect(card_x + 48.0, card_y + 140.0, card_w - 96.0, 1.0, COLOR_HUD_BORDER)

        self.draw_text(
            "Pressione ENTER ou ESPAÇO para iniciar",
            center_x,
            card_y + 178.0,
            26,
            COLOR_UI_ACCENT,
            align="center",
            shadow=True,
        )
        draw_rect(card_x + 48.0, card_y + 214.0, card_w - 96.0, 1.0, COLOR_HUD_BORDER)

        self.draw_text(
            "Mover: Setas ou W / A / S / D",
            center_x,
            card_y + 244.0,
            20,
            COLOR_UI_TEXT,
            align="center",
        )
        self.draw_text(
            "Reiniciar: R   |   Sair: ESC",
            center_x,
            card_y + 276.0,
            20,
            COLOR_UI_MUTED,
            align="center",
        )

    def _draw_result_card(
        self,
        title: str,
        title_color: ColorRGB,
        subtitle: str,
        score: int,
        detail: str,
        action_hint: str,
    ) -> None:
        """Renderiza o cartão centralizado usado nas telas de vitória e derrota."""
        playfield_y = float(TILE_SIZE)
        playfield_h = float(WINDOW_HEIGHT - TILE_SIZE)
        draw_rect_alpha(0.0, playfield_y, float(WINDOW_WIDTH), playfield_h, COLOR_UI_OVERLAY, 0.68)

        card_w, card_h = 500.0, 290.0
        card_x = (WINDOW_WIDTH - card_w) / 2.0
        card_y = playfield_y + (playfield_h - card_h) / 2.0
        center_x = WINDOW_WIDTH / 2.0

        draw_rect_alpha(card_x, card_y, card_w, card_h, COLOR_UI_PANEL, 0.95)
        draw_rect_outline(card_x, card_y, card_w, card_h, title_color, line_width=2.0)

        self.draw_text(title, center_x, card_y + 56.0, 48, title_color, align="center", shadow=True)
        self.draw_text(subtitle, center_x, card_y + 102.0, 22, COLOR_UI_MUTED, align="center")
        draw_rect(card_x + 48.0, card_y + 128.0, card_w - 96.0, 1.0, COLOR_HUD_BORDER)

        self.draw_text(
            f"Pontuação: {score}",
            center_x,
            card_y + 162.0,
            30,
            COLOR_UI_ACCENT,
            align="center",
        )
        self.draw_text(detail, center_x, card_y + 198.0, 22, COLOR_UI_TEXT, align="center")
        draw_rect(card_x + 48.0, card_y + 224.0, card_w - 96.0, 1.0, COLOR_HUD_BORDER)

        self.draw_text(
            f"{action_hint}   |   ESC: Sair",
            center_x,
            card_y + 256.0,
            20,
            COLOR_UI_MUTED,
            align="center",
        )

    def draw_victory_overlay(self, score: int, lives: int, high_score: int) -> None:
        """Exibe a tela de vitória ao concluir todas as travessias."""
        self._draw_result_card(
            title="VITÓRIA!",
            title_color=COLOR_UI_VICTORY,
            subtitle="Todas as travessias concluídas!",
            score=score,
            detail=f"Vidas restantes: {lives}   |   Recorde: {high_score}",
            action_hint="ENTER / ESPAÇO / R: Jogar novamente",
        )

    def draw_game_over_overlay(
        self,
        score: int,
        goals: int,
        goals_to_win: int,
        high_score: int,
    ) -> None:
        """Exibe a tela de derrota quando as vidas chegam a zero."""
        self._draw_result_card(
            title="FIM DE JOGO",
            title_color=COLOR_UI_DANGER,
            subtitle="Você ficou sem vidas!",
            score=score,
            detail=f"Chegadas: {goals}/{goals_to_win}   |   Recorde: {high_score}",
            action_hint="ENTER / ESPAÇO / R: Reiniciar",
        )

    def cleanup(self) -> None:
        """Libera todas as texturas OpenGL armazenadas no cache."""
        for entry in self._textures.values():
            delete_texture(entry.texture_id)
        self._textures.clear()
        self._fonts.clear()