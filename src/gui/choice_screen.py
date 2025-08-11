from typing import List, Optional

import pygame
from moviepy.editor import *

from util import gui_utils as Tools
from util import ptext
from util.button import Button
from util.constants import (
    BLACK,
    BLUE,
    DISPLAY_H_CENTER,
    DISPLAY_W_CENTER,
    DISPLAY_WIDTH,
    GREEN,
    HB,
    M_SIZE,
    MARGIN_H,
    MARGIN_W,
    RED,
    S_SIZE,
    WB,
    WHITE,
)


class ChoiceScreens:
    """Yes/No, probe end, classification, etc."""

    def __init__(self, display: pygame.Surface, clock: pygame.time.Clock):
        self.display = display
        self.clock = clock

    def probe_end(self) -> int:
        """
        Ask whether to repeat probe.
        Returns: 0 = 'Erneut üben', 1 = 'Experiment starten'
        """
        text = "Wollen Sie den Probedurchlauf erneut starten?"
        clf_buttons: Optional[Button] = None
        xs: Optional[List[float]] = None
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse = pygame.mouse.get_pos()
                    if clf_buttons is not None and xs is not None:
                        ind = clf_buttons.catch_click_group(mouse, xs)
                        if ind != -1:
                            return ind
            self.display.fill(WHITE)
            Tools.blit_one_line_at_center(text, M_SIZE, DISPLAY_H_CENTER - MARGIN_H)
            labels = ["Erneut üben", "Experiment starten"]
            clf_buttons = Button(
                HB,
                WB * 1.3,
                DISPLAY_W_CENTER / 2 - WB / 2.5,
                DISPLAY_H_CENTER + MARGIN_H,
                "Arial",
                S_SIZE,
            )
            xs = clf_buttons.draw_group(
                self.display, labels, DISPLAY_WIDTH / 8, WHITE, [BLUE, BLUE]
            )
            pygame.display.update()
            self.clock.tick(60)

    def repeat(self, text: str, case: str = "after") -> int:
        """
        Ask whether to watch the video again.
        Returns: 0 = 'Ja', 1 = 'Nein'
        """
        clf_buttons: Optional[Button] = None
        xs: Optional[List[float]] = None
        pygame.event.clear()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
                    mouse = pygame.mouse.get_pos()
                    if clf_buttons is not None and xs is not None:
                        ind = clf_buttons.catch_click_group(mouse, xs)
                        if ind != -1:
                            pygame.event.clear()
                            return ind
            self.display.fill(WHITE)
            if case == "after":
                Tools.blit_one_line_at_center(text, M_SIZE, DISPLAY_H_CENTER - MARGIN_H)
            else:
                ptext.draw(
                    text,
                    (MARGIN_W * 1.5, DISPLAY_H_CENTER - MARGIN_H * 2),
                    sysfontname="Arial",
                    fontsize=M_SIZE,
                    width=DISPLAY_WIDTH - MARGIN_W,
                    color=BLACK,
                )
            labels = ["Ja", "Nein"]
            clf_buttons = Button(
                HB,
                WB,
                DISPLAY_W_CENTER / 2,
                DISPLAY_H_CENTER + MARGIN_H,
                "Arial",
                S_SIZE,
            )
            xs = clf_buttons.draw_group(
                self.display, labels, DISPLAY_WIDTH / 8, WHITE, [BLUE, BLUE]
            )
            pygame.display.update()
            self.clock.tick(60)

    def classify(self) -> tuple[int, float]:
        """
        Classification screen.
        Returns: (choice, reaction_time_seconds) with choice index:
                 0='Unauffällig', 1='Auffällig'
        """
        pygame.time.delay(150)
        pygame.mouse.set_pos((DISPLAY_W_CENTER, DISPLAY_H_CENTER))
        start = pygame.time.get_ticks()
        clf_buttons: Optional[Button] = None
        xs: Optional[List[float]] = None
        pygame.event.clear()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse = pygame.mouse.get_pos()
                    if clf_buttons is not None and xs is not None:
                        ind = clf_buttons.catch_click_group(mouse, xs)
                        if ind != -1:
                            rt = (pygame.time.get_ticks() - start) / 1000
                            pygame.event.clear()
                            pygame.time.delay(50)
                            return ind, rt
            self.display.fill(WHITE)
            Tools.blit_one_line_at_center(
                "Klassifizieren Sie bitte die Aufnahme:",
                M_SIZE,
                DISPLAY_H_CENTER - MARGIN_H,
            )
            labels = ["Unauffällig", "Auffällig"]
            clf_buttons = Button(
                HB,
                WB,
                DISPLAY_W_CENTER / 2,
                DISPLAY_H_CENTER + MARGIN_H,
                "Arial",
                S_SIZE,
            )
            xs = clf_buttons.draw_group(
                self.display, labels, DISPLAY_WIDTH / 8, WHITE, [GREEN, RED]
            )
            pygame.display.update()
            self.clock.tick(60)

    def screen_wait(self):
        """Wait screen that exits on SPACE."""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    return
            self.display.fill(WHITE)
            Tools.blit_one_line_at_center(
                "Bitte wenden Sie sich an den Versuchsleiter",
                M_SIZE,
                DISPLAY_H_CENTER - MARGIN_H,
            )
            pygame.display.update()
            self.clock.tick(60)

    def thanks_screen(self):
        """Final screen; returns on SPACE."""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    return
            self.display.fill(WHITE)
            Tools.blit_one_line_at_center(
                "Vielen Dank für Ihre Teilnahme!", M_SIZE, DISPLAY_H_CENTER - MARGIN_H
            )
            Tools.blit_one_line_at_center(
                "Drücken Sie die Leertaste, um das Experiment zu beenden.",
                M_SIZE,
                DISPLAY_H_CENTER + MARGIN_H,
            )
            pygame.display.update()
            self.clock.tick(60)
