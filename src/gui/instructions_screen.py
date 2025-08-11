import pygame
from moviepy.editor import *

from util import gui_utils as Tools
from util.constants import (
    DISPLAY_H_CENTER,
    DISPLAY_W_CENTER,
    MARGIN_H,
    MARGIN_W,
    S_SIZE,
)


class InstructionScreens:
    """All instruction-like blocking screens (text/image)."""

    def __init__(self, display: pygame.Surface, clock: pygame.time.Clock):
        self.display = display
        self.clock = clock

    @staticmethod
    def _read(path: str) -> str:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    def welcome(self):
        instructions = (
            "Herzlich Willkommen zu diesem Experiment zur digitalen Auskultation!\n\n"
            "Im Folgenden werden Sie verschiedene Fragebögen und Aufgaben erhalten.\n\n"
            "Die Instruktionen erhalten Sie alle hier am Computer.\n\n"
            "Bei Fragen wenden Sie sich bitte an die Versuchsleitung."
        )
        Tools.screen_with_text(
            self.display,
            instructions,
            (DISPLAY_W_CENTER - DISPLAY_W_CENTER / 1.8, DISPLAY_H_CENTER - MARGIN_H),
            S_SIZE,
            self.clock,
        )

    def instruct(self):
        """Reads and shows intro instructions. Other instruct* methods are variants of this."""
        instructions = self._read("../instructions/instructions_intro")
        title1, text1, *_ = instructions.split("\n\n\n", 4)
        Tools.screen_with_text(
            self.display,
            text1,
            (MARGIN_W, MARGIN_H * 1.3),
            S_SIZE,
            self.clock,
            title=title1,
        )

    def instruct2(self):
        Tools.screen_with_image(self.display, "../instructions/systeminfo.png")
        instructions = self._read("../instructions/instructions_spectr2")
        title2, text2 = instructions.split("\n", 1)
        Tools.screen_with_text(
            self.display,
            text2,
            (MARGIN_W, MARGIN_H * 1.3),
            S_SIZE,
            self.clock,
            title=title2,
        )

    def group_instruct(self, mode: str = ""):
        first = "../instructions/probe_a" if mode == "A" else "../instructions/probe_b"
        for src in (first, "../instructions/probe_2"):
            lines = self._read(src)
            title, body = lines.split("\n\n\n", 1)
            Tools.screen_with_text(
                self.display,
                body,
                (MARGIN_W, MARGIN_H * 1.3),
                S_SIZE,
                self.clock,
                title=title,
            )

    def instruct_probe(self):
        text = self._read("../instructions/probe_a")
        title, body = text.split("\n", 1)
        Tools.screen_with_text(
            self.display, body, (MARGIN_W, MARGIN_H), S_SIZE, self.clock, title=title
        )

    def exp_break20(self):
        instructions = self._read("../instructions/breakafter20")
        Tools.screen_with_text(
            self.display, instructions, (MARGIN_W, MARGIN_H * 2.5), S_SIZE, self.clock
        )

    def exp_start(self):
        instructions = self._read("../instructions/post_example_instructions")
        Tools.screen_with_text(
            self.display, instructions, (MARGIN_W, MARGIN_H * 2.5), S_SIZE, self.clock
        )
