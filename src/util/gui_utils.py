import sys
from typing import List, Optional, Sequence, Tuple

import pygame

from . import ptext
from .button import Button
from .constants import (
    BLACK,
    BLUE,
    CLOCK,
    DISPLAY_HEIGHT,
    DISPLAY_W_CENTER,
    DISPLAY_WIDTH,
    FONTNAME,
    HB,
    MARGIN_W,
    MEDIUM_FONT,
    SIZE,
    SMALL_FONT,
    WB,
    WHITE,
    XB,
    YB,
    X,
    Y,
)
from .utils import text_size


def text_objects(text: str, font: pygame.font.Font, color: Tuple[int, int, int]):
    surf = font.render(text, True, color)
    return surf, surf.get_rect()


def multiline(text: Sequence[str], font: pygame.font.Font, color: Tuple[int, int, int]):
    return [font.render(line, True, color) for line in text]


def scale_buttons(xs: Sequence[float], mouse: Tuple[int, int]) -> Optional[int]:
    # Returns 1..5 depending on which scale box is clicked
    for i, x0 in enumerate(xs):
        if x0 + SIZE >= mouse[0] >= x0 and Y + SIZE >= mouse[1] >= Y:
            return i + 1
    return None


def blit_scale(display: pygame.Surface, text: Sequence[str]) -> List[float]:
    xs: List[float] = []
    for i in range(5):
        x_t = SIZE * 3.7 * i + SIZE * 2
        label = multiline(text[i].split("  ", 1), SMALL_FONT, BLACK)
        for line_idx, lbl in enumerate(label):
            display.blit(lbl, (x_t - X / 3.7, Y * 1.3 + (line_idx * SIZE / 2)))
        num_surf, num_rect = text_objects(str(i + 1), MEDIUM_FONT, WHITE)
        xs.append(x_t - X / 4)
        num_rect.center = (x_t / 1.01, (Y + (SIZE / 2)))
        pygame.draw.rect(display, (20, 20, 245), ((x_t - X / 4), Y, SIZE, SIZE))
        display.blit(num_surf, num_rect)
    return xs


def draw_weiter(display: pygame.Surface) -> Button:
    btn = Button(HB, WB, XB, YB + (HB / 2), FONTNAME, 30)
    btn.draw_button(display, "Weiter", WHITE, BLUE)
    return btn


def blit_one_line_at_center(text: str, size: int, y: float, x: float = 0):
    t_w, _ = text_size(text, size)
    ptext.draw(
        text,
        (DISPLAY_W_CENTER - (t_w + x) / 2, y),
        sysfontname=FONTNAME,
        fontsize=size,
        width=DISPLAY_WIDTH - MARGIN_W,
        color=BLACK,
    )


def screen_with_text(
    display: pygame.Surface,
    text: str,
    pos: Tuple[float, float],
    text_size_px: int,
    clk: pygame.time.Clock,
    title: str = "",
    image: str = "",
) -> bool:
    """Blocking screen that shows text (and optional title/image) and returns on 'Weiter'."""
    intro = True
    weiter_button: Optional[Button] = None
    pygame.event.clear()
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                if weiter_button is not None and weiter_button.catch_click(mouse, True):
                    return True

        display.fill(WHITE)
        if title:
            ptext.draw(
                title,
                pos,
                sysfontname=FONTNAME,
                fontsize=int(text_size_px * 1.5),
                width=DISPLAY_WIDTH - MARGIN_W * 1.5,
                color=BLACK,
                bold=True,
            )
            ptext.draw(
                text,
                (pos[0], pos[1] + text_size_px * 1.5),
                sysfontname=FONTNAME,
                fontsize=text_size_px,
                width=DISPLAY_WIDTH - MARGIN_W * 1.5,
                color=BLACK,
            )
        else:
            ptext.draw(
                text,
                pos,
                sysfontname=FONTNAME,
                fontsize=text_size_px,
                width=DISPLAY_WIDTH - MARGIN_W * 1.5,
                color=BLACK,
            )

        if image:
            imp = pygame.image.load(image).convert()
            imp = pygame.transform.smoothscale(
                imp, (int(DISPLAY_WIDTH * 0.48), int(DISPLAY_HEIGHT * 0.5))
            )
            display.blit(imp, (DISPLAY_WIDTH * 0.5, DISPLAY_HEIGHT * 0.28))
        weiter_button = draw_weiter(display)
        pygame.display.update()
        clk.tick(60)
    return True  # never reached


def screen_with_image(display: pygame.Surface, image: str) -> bool:
    """Blocking screen that shows an image and returns on 'Weiter'."""
    intro = True
    weiter_button: Optional[Button] = None
    pygame.event.clear()
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                if weiter_button is not None and weiter_button.catch_click(mouse, True):
                    return True
        display.fill(WHITE)
        if image:
            imp = pygame.image.load(image).convert()
            imp = pygame.transform.smoothscale(
                imp, (int(DISPLAY_WIDTH * 0.8), int(DISPLAY_HEIGHT * 0.8))
            )
            display.blit(imp, (DISPLAY_WIDTH * 0.05, DISPLAY_HEIGHT * 0.05))
        weiter_button = draw_weiter(display)
        pygame.display.update()
        CLOCK.tick(60)
    return True
