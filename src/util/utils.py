import sys
from datetime import date
from typing import Tuple

import pandas as pd
import pygame

from .constants import (
    BLACK,
    DISPLAY_HEIGHT,
    DISPLAY_WIDTH,
    FONTNAME,
    MEDIUM_FONT,
    WHITE,
)


def text_size(text: str, fontsize: int) -> Tuple[int, int]:
    return pygame.font.SysFont(FONTNAME, fontsize).size(text)


def get_key(display: pygame.Surface, clk: pygame.time.Clock) -> int:
    """Numeric key entry screen. Returns an int in [0, 35]."""
    prompt = "Enter the key and press 'Return': "
    key = ""
    digits = {
        pygame.K_0,
        pygame.K_1,
        pygame.K_2,
        pygame.K_3,
        pygame.K_4,
        pygame.K_5,
        pygame.K_6,
        pygame.K_7,
        pygame.K_8,
        pygame.K_9,
    }
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    key = key[:-1]
                elif event.key == pygame.K_RETURN:
                    try:
                        v = int(key)
                        if 0 <= v < 36:
                            return v
                    except ValueError:
                        pass
                    key = ""
                elif event.key in digits:
                    key += event.unicode

        display.fill(WHITE)
        display.blit(
            MEDIUM_FONT.render(prompt, True, BLACK),
            (DISPLAY_WIDTH * 0.1, DISPLAY_HEIGHT / 2),
        )
        display.blit(
            MEDIUM_FONT.render(key, True, BLACK),
            (DISPLAY_WIDTH * 0.7, DISPLAY_HEIGHT / 2),
        )
        pygame.display.flip()
        clk.tick(60)


def set_filename(group: str, key: int) -> str:
    return f"{group}{key}_{date.today()}"


def set_group(key: int) -> str:
    return "A" if key % 2 == 0 else "B"


def generate_trial_dataset():
    cols = [
        "seq",
        "repeat",
        "opinion",
        "react_time",
        "confidence",
        "repeat2",
        "opinion2",
        "react_time2",
        "confidence2",
        "use",
        "trust",
    ]
    return pd.DataFrame(columns=cols)
