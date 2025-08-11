import sys
from typing import Tuple

import pygame

from .constants import (
    BLACK,
    CLOCK,
    DISPLAY_HEIGHT,
    DISPLAY_WIDTH,
    HB,
    LBLUE,
    RED,
    SMALL_FONT,
    WB,
    WHITE,
    XB,
    YB,
)
from .gui_utils import draw_weiter, text_objects


def text_field(display: pygame.Surface, q_text: str) -> str:
    """Blocking multiline text input field. Returns the entered text upon 'Weiter' click."""
    base_font = SMALL_FONT
    user_text = ""
    lines: list[str] = []
    positions: list[Tuple[int, int]] = []

    border_rect = pygame.Rect(
        DISPLAY_WIDTH * 0.097,
        DISPLAY_HEIGHT / 3.05,
        DISPLAY_WIDTH * 0.81,
        DISPLAY_HEIGHT * 0.51,
    )
    field_rect = pygame.Rect(
        DISPLAY_WIDTH * 0.1,
        DISPLAY_HEIGHT / 3,
        DISPLAY_WIDTH * 0.8,
        DISPLAY_HEIGHT * 0.5,
    )
    x = int(field_rect.x + DISPLAY_WIDTH * 0.02)
    y = int(field_rect.y + DISPLAY_HEIGHT * 0.02)
    input_rect = pygame.Rect(x, y, 5, 40)

    color_active = (240, 235, 235)
    color_passive = (245, 245, 245)
    color = color_passive

    active = False
    cursor_on = True
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                # Click on "Weiter"
                if XB + WB > mouse[0] > XB and YB + HB > mouse[1] > YB:
                    lines.append(user_text)
                    return " ".join([s for s in lines if s]).strip()
                active = field_rect.collidepoint(event.pos)
            if event.type == pygame.KEYDOWN:
                if y >= field_rect.y + field_rect.h - DISPLAY_HEIGHT * 0.03:
                    cursor_on = False
                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                    if not user_text and positions:
                        # merge with previous line
                        user_text = lines.pop()
                        x, y = positions.pop()
                elif event.key == pygame.K_RETURN:
                    lines.append(user_text)
                    positions.append((x, y))
                    user_text = ""
                    y += SMALL_FONT.get_height()
                    x = field_rect.x + int(DISPLAY_WIDTH * 0.02)
                elif (
                    SMALL_FONT.size(user_text)[0] + DISPLAY_WIDTH * 0.02
                    >= field_rect.w - DISPLAY_WIDTH * 0.02
                ):
                    lines.append(user_text)
                    positions.append((x, y))
                    user_text = ""
                    y += SMALL_FONT.get_height()
                    x = field_rect.x + int(DISPLAY_WIDTH * 0.02)
                else:
                    user_text += event.unicode

        display.fill(WHITE)
        q_surf, q_rect = text_objects(q_text, SMALL_FONT, BLACK)
        q_rect.center = (DISPLAY_WIDTH * 0.4, DISPLAY_HEIGHT / 5)
        display.blit(q_surf, q_rect)

        color = color_active if active else color_passive
        pygame.draw.rect(display, BLACK, border_rect)
        pygame.draw.rect(display, color, field_rect)

        if cursor_on:
            pygame.draw.rect(display, LBLUE, input_rect)
        else:
            warn, wr = text_objects("Zeichenlimit erreicht", SMALL_FONT, RED)
            wr.center = (DISPLAY_WIDTH / 2, DISPLAY_HEIGHT / 3.5)
            display.blit(warn, wr)

        for (lx, ly), text_line in zip(positions, lines):
            line_surf = base_font.render(text_line, True, BLACK)
            display.blit(line_surf, (lx, ly))
        text_surf = base_font.render(user_text, True, BLACK)
        display.blit(text_surf, (x, y))

        input_rect.x = text_surf.get_width() + field_rect.x + int(DISPLAY_WIDTH * 0.02)
        input_rect.y = y

        draw_weiter(display)
        pygame.display.flip()
        CLOCK.tick(60)
