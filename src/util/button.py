from typing import List, Optional, Sequence, Tuple

import pygame

from . import ptext


class Button:
    """Simple rectangle button with text."""

    def __init__(
        self,
        height: float,
        width: float,
        x: float,
        y: float,
        font_name: str,
        font_size: int,
    ):
        self.h = height
        self.w = width
        self.x = x
        self.y = y
        self.fontname = font_name
        self.fontsize = font_size
        self._group_xs: List[float] = []

    def draw_button(
        self,
        display: pygame.Surface,
        text: str,
        color_t: Tuple[int, int, int],
        color_r: Tuple[int, int, int],
        bold: bool = True,
    ):
        pygame.draw.rect(display, color_r, (self.x, self.y, self.w, self.h))
        t_w, t_h = pygame.font.SysFont(self.fontname, self.fontsize).size(text)
        ptext.draw(
            text,
            (self.x + self.w / 2 - t_w / 2, self.y + self.h / 2 - t_h / 2),
            sysfontname=self.fontname,
            fontsize=self.fontsize,
            width=self.w - self.w * 0.1,
            color=color_t,
            bold=bold,
        )

    def draw_group(
        self,
        display: pygame.Surface,
        text: Sequence[str],
        distance: float,
        color_t: Tuple[int, int, int],
        color_r,
        text_description: Optional[Sequence[str]] = None,
        color_d: Tuple[int, int, int] = (0, 0, 0),
        bold: bool = True,
    ) -> List[float]:
        self._group_xs = []
        x_temp = self.x
        for i, label in enumerate(text):
            color = color_r[i] if isinstance(color_r, list) else color_r
            self._group_xs.append(x_temp)
            self.x = x_temp
            self.draw_button(display, str(label), color_t, color, bold=bold)
            if text_description is not None:
                ptext.draw(
                    str(text_description[i]),
                    (self.x, self.y + self.h * 1.5),
                    sysfontname=self.fontname,
                    fontsize=self.fontsize,
                    width=self.w,
                    color=color_d,
                )
            x_temp += distance + self.w
        return self._group_xs

    def catch_click(self, mouse: Tuple[int, int], output):
        if self.x + self.w > mouse[0] > self.x and self.y + self.h > mouse[1] > self.y:
            return output
        return None

    def catch_click_group(self, mouse: Tuple[int, int], xs: Sequence[float]) -> int:
        for x in xs:
            if x + self.w > mouse[0] > x and self.y + self.h > mouse[1] > self.y:
                return xs.index(x)
        return -1
