"""Definição de faixas de tráfego e veículos móveis do jogo."""

from dataclasses import dataclass

from OpenGL.GL import glPopMatrix, glPushMatrix, glScalef, glTranslatef

from src.config import (
    COLOR_HEADLIGHT,
    COLOR_SHADOW,
    COLOR_TAILLIGHT,
    COLOR_TRUCK_CAB_AMBER,
    COLOR_TRUCK_CAB_TEAL,
    COLOR_TRUCK_CARGO,
    COLOR_VEHICLE_BLUE,
    COLOR_VEHICLE_CYAN,
    COLOR_VEHICLE_ORANGE,
    COLOR_VEHICLE_PURPLE,
    COLOR_VEHICLE_RED,
    COLOR_VEHICLE_WHEEL,
    COLOR_VEHICLE_WINDOW,
    COLOR_VEHICLE_YELLOW,
    TILE_SIZE,
    VEHICLE_HEIGHT,
    ColorRGB,
)
from src.renderer import draw_rect, draw_rect_alpha


def _shade(color: ColorRGB, factor: float) -> ColorRGB:
    """Ajusta o brilho de uma cor RGB mantendo os canais em [0.0, 1.0]."""
    return (
        min(1.0, max(0.0, color[0] * factor)),
        min(1.0, max(0.0, color[1] * factor)),
        min(1.0, max(0.0, color[2] * factor)),
    )


@dataclass(frozen=True)
class LaneSpec:
    """Especificação de uma faixa de tráfego."""

    row: int
    direction: int  # 1 = direita, -1 = esquerda
    speed: float  # pixels por segundo
    width: int
    kind: str  # "car" ou "truck"
    color: ColorRGB
    count: int
    spacing: int
    initial_offset: float


# Bloco inferior (faixas 7–10) mais moderado; superior (faixas 2–5) mais rápido
LANE_SPECS: tuple[LaneSpec, ...] = (
    LaneSpec(10, -1, 110.0, 64, "car", COLOR_VEHICLE_RED, 3, 320, 40.0),
    LaneSpec(9, 1, 145.0, 96, "truck", COLOR_TRUCK_CAB_AMBER, 2, 460, 120.0),
    LaneSpec(8, -1, 185.0, 60, "car", COLOR_VEHICLE_BLUE, 3, 300, 210.0),
    LaneSpec(7, 1, 130.0, 112, "truck", COLOR_TRUCK_CAB_TEAL, 2, 470, 30.0),
    LaneSpec(5, 1, 165.0, 64, "car", COLOR_VEHICLE_ORANGE, 3, 300, 150.0),
    LaneSpec(4, -1, 230.0, 68, "car", COLOR_VEHICLE_YELLOW, 2, 460, 90.0),
    LaneSpec(3, 1, 155.0, 116, "truck", COLOR_VEHICLE_PURPLE, 2, 480, 260.0),
    LaneSpec(2, -1, 250.0, 62, "car", COLOR_VEHICLE_CYAN, 3, 310, 10.0),
)


class Vehicle:
    """Representa um veículo que percorre uma faixa horizontal com reciclagem contínua."""

    def __init__(
        self,
        x: float,
        row: int,
        width: int,
        direction: int,
        speed: float,
        kind: str,
        color: ColorRGB,
        track_span: float,
    ) -> None:
        self.x: float = x
        self.row: int = row
        self.width: int = width
        self.height: int = VEHICLE_HEIGHT
        self.y: float = row * TILE_SIZE + (TILE_SIZE - self.height) / 2.0
        self.direction: int = direction
        self.speed: float = speed
        self.kind: str = kind
        self.color: ColorRGB = color
        self.left_bound: float = -float(width)
        self.track_span: float = track_span

    def update(self, dt: float, speed_multiplier: float = 1.0) -> None:
        """Desloca o veículo e faz o wrap-around preservando o espaçamento da faixa."""
        delta_x = self.direction * self.speed * speed_multiplier * dt
        offset = (self.x - self.left_bound + delta_x) % self.track_span
        self.x = self.left_bound + offset

    def get_rect(self) -> tuple[float, float, float, float]:
        """Retorna a caixa delimitadora (x, y, largura, altura) para colisões AABB."""
        return (self.x, self.y, float(self.width), float(self.height))

    def draw(self) -> None:
        """Renderiza sombra projetada fixa e o veículo espelhado conforme o sentido."""
        draw_rect_alpha(
            self.x + 3.0,
            self.y + 4.0,
            float(self.width),
            float(self.height),
            COLOR_SHADOW,
            0.30,
        )

        center_x = self.x + self.width / 2.0
        center_y = self.y + self.height / 2.0

        glPushMatrix()
        glTranslatef(center_x, center_y, 0.0)
        glScalef(float(self.direction), 1.0, 1.0)

        if self.kind == "truck":
            self._draw_truck()
        else:
            self._draw_car()

        glPopMatrix()

    def _draw_car(self) -> None:
        """Desenha um carro voltado para +X (direita) centrado na origem local."""
        half_w = self.width / 2.0
        w = float(self.width)

        # Rodas (dentro dos limites de height=34 para manter alinhamento com a hitbox)
        draw_rect(-half_w + 8.0, -17.0, 12.0, 4.0, COLOR_VEHICLE_WHEEL)
        draw_rect(-half_w + 8.0, 13.0, 12.0, 4.0, COLOR_VEHICLE_WHEEL)
        draw_rect(half_w - 20.0, -17.0, 12.0, 4.0, COLOR_VEHICLE_WHEEL)
        draw_rect(half_w - 20.0, 13.0, 12.0, 4.0, COLOR_VEHICLE_WHEEL)

        # Carroceria
        draw_rect(-half_w, -15.0, w, 30.0, self.color)

        # Vidro traseiro, teto e para-brisa
        draw_rect(-half_w + 9.0, -11.0, 6.0, 22.0, COLOR_VEHICLE_WINDOW)
        draw_rect(-half_w + 15.0, -11.0, w - 34.0, 22.0, _shade(self.color, 1.15))
        draw_rect(half_w - 19.0, -11.0, 9.0, 22.0, COLOR_VEHICLE_WINDOW)

        # Faróis (frente em +X) e lanternas traseiras (-X)
        draw_rect(half_w - 3.0, -12.0, 3.0, 6.0, COLOR_HEADLIGHT)
        draw_rect(half_w - 3.0, 6.0, 3.0, 6.0, COLOR_HEADLIGHT)
        draw_rect(-half_w, -12.0, 3.0, 6.0, COLOR_TAILLIGHT)
        draw_rect(-half_w, 6.0, 3.0, 6.0, COLOR_TAILLIGHT)

    def _draw_truck(self) -> None:
        """Desenha um caminhão voltado para +X (direita) centrado na origem local."""
        half_w = self.width / 2.0
        trailer_w = float(self.width) - 30.0

        # Rodas da carroceria (duas duplas) e da cabine
        for wheel_x in (-half_w + 10.0, -half_w + 26.0, half_w - 20.0):
            draw_rect(wheel_x, -17.0, 12.0, 4.0, COLOR_VEHICLE_WHEEL)
            draw_rect(wheel_x, 13.0, 12.0, 4.0, COLOR_VEHICLE_WHEEL)

        # Carroceria traseira com relevo interno
        draw_rect(-half_w, -15.0, trailer_w, 30.0, COLOR_TRUCK_CARGO)
        draw_rect(-half_w + 4.0, -12.0, trailer_w - 8.0, 24.0, _shade(COLOR_TRUCK_CARGO, 0.90))

        # Engate entre carroceria e cabine
        draw_rect(half_w - 30.0, -5.0, 4.0, 10.0, COLOR_VEHICLE_WHEEL)

        # Cabine e para-brisa
        draw_rect(half_w - 26.0, -14.0, 26.0, 28.0, self.color)
        draw_rect(half_w - 11.0, -11.0, 6.0, 22.0, COLOR_VEHICLE_WINDOW)

        # Faróis e lanternas traseiras
        draw_rect(half_w - 3.0, -11.0, 3.0, 5.0, COLOR_HEADLIGHT)
        draw_rect(half_w - 3.0, 6.0, 3.0, 5.0, COLOR_HEADLIGHT)
        draw_rect(-half_w, -12.0, 3.0, 6.0, COLOR_TAILLIGHT)
        draw_rect(-half_w, 6.0, 3.0, 6.0, COLOR_TAILLIGHT)


class TrafficManager:
    """Gerencia criação, atualização, reinício e renderização de todos os veículos."""

    def __init__(self) -> None:
        self.vehicles: list[Vehicle] = []
        self.reset()

    def reset(self) -> None:
        """Recria as faixas nas posições iniciais com espaçamento constante."""
        self.vehicles.clear()
        for spec in LANE_SPECS:
            track_span = float(spec.count * spec.spacing)
            left_bound = -float(spec.width)
            for idx in range(spec.count):
                x = left_bound + ((spec.initial_offset + idx * spec.spacing) % track_span)
                self.vehicles.append(
                    Vehicle(
                        x=x,
                        row=spec.row,
                        width=spec.width,
                        direction=spec.direction,
                        speed=spec.speed,
                        kind=spec.kind,
                        color=spec.color,
                        track_span=track_span,
                    )
                )

    def update(self, dt: float, speed_multiplier: float = 1.0) -> None:
        """Avança a simulação de todos os veículos."""
        for vehicle in self.vehicles:
            vehicle.update(dt, speed_multiplier)

    def draw(self) -> None:
        """Renderiza todos os veículos ativos."""
        for vehicle in self.vehicles:
            vehicle.draw()