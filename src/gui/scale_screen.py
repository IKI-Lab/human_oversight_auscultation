from typing import List, Optional, Sequence

import pygame
from moviepy.editor import *

from util import gui_utils as Tools
from util.constants import (
    DISPLAY_H_CENTER,
    DISPLAY_HEIGHT,
    DISPLAY_W_CENTER,
    M_SIZE,
    MARGIN_H,
    MARGIN_W,
    WHITE,
)


class ScaleScreens:
    """5-point scale questions (confidence, trust, usefulness, difficulty)."""

    def __init__(self, display: pygame.Surface, clock: pygame.time.Clock):
        self.display = display
        self.clock = clock

    def _measure(self, prompt: str, scale_text: Sequence[str]) -> int:
        pygame.time.delay(100)
        xs: Optional[List[float]] = None
        pygame.mouse.set_pos((DISPLAY_W_CENTER, DISPLAY_HEIGHT - 2 * MARGIN_H))
        pygame.event.clear()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse = pygame.mouse.get_pos()
                    if xs is not None:
                        result = Tools.scale_buttons(xs, mouse)
                        if result is not None:
                            return result
            self.display.fill(WHITE)
            Tools.blit_one_line_at_center(
                prompt, M_SIZE, DISPLAY_H_CENTER - 3 * MARGIN_H, x=-MARGIN_W / 2
            )
            xs = Tools.blit_scale(self.display, scale_text)
            pygame.display.update()
            self.clock.tick(60)

    def measure_confidence(self) -> int:
        return self._measure(
            "Wie sicher sind Sie sich in Hinblick auf den festgelegten Befund?",
            [
                "Gar nicht  sicher - ich rate",
                "Nicht sehr  sicher",
                "Einigermaßen  sicher",
                "Ziemlich  sicher",
                "Vollkommen  sicher",
            ],
        )

    def measure_trust(self) -> int:
        return self._measure(
            "Ich vertraue dem System.",
            [
                "Stimme gar  nicht zu",
                "Stimme eher  nicht zu",
                "Neutral",
                "Stimme eher  zu",
                "Stimme  vollkommen zu",
            ],
        )

    def measure_usefullness(self) -> int:
        return self._measure(
            "Ich finde das System für diese Aufgabe sehr nützlich.",
            [
                "Stimme gar  nicht zu",
                "Stimme eher  nicht zu",
                "Neutral",
                "Stimme eher  zu",
                "Stimme  vollkommen zu",
            ],
        )

    def measure_diff(self) -> int:
        return self._measure(
            "Geben Sie bitte an, wie schwierig diese Aufgabe für Sie war.",
            [
                "sehr  leicht",
                "eher  leicht",
                "mittel  schwierig",
                "eher  schwierig",
                "sehr  schwierig",
            ],
        )
