from typing import List, Optional

import pandas as pd
import pygame
from moviepy.editor import *

from util import gui_utils as Tools
from util import ptext
from util.button import Button
from util.constants import (
    BLACK,
    BLUE,
    DISPLAY_H_CENTER,
    DISPLAY_HEIGHT,
    DISPLAY_W_CENTER,
    DISPLAY_WIDTH,
    GREEN,
    HB,
    M_SIZE,
    MARGIN_H,
    MARGIN_W,
    PATH,
    RED,
    S_SIZE,
    WB,
    WHITE,
)

pygame.init()
stimuli_path = PATH + "stimuli/"
names = pd.read_csv(stimuli_path + "csv/" + "namen.csv", sep=";")


class StimuliPlayer:
    """Audio/video playback and vignette/info screens."""

    def __init__(self, display: pygame.Surface, clock: pygame.time.Clock):
        self.display = display
        self.clock = clock

    def vignette(self, trial: pd.Series):
        vignette = "Die folgende Aufnahme präsentiert:\n\n" + str(trial[1])
        Tools.screen_with_text(
            self.display,
            vignette,
            (MARGIN_W, DISPLAY_H_CENTER - MARGIN_H),
            S_SIZE,
            self.clock,
        )

    def play_record(self, trial: pd.Series):
        """
        Shows a PLAY screen and plays the audio once clicked.
        Preserves your original 110% delay to avoid cutting tails.
        """
        record = pygame.mixer.Sound(stimuli_path + "audio/" + trial[2])
        play_button: Optional[Button] = None
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse = pygame.mouse.get_pos()
                    if play_button is not None and play_button.catch_click(mouse, True):
                        len_rec = int(record.get_length())
                        pygame.mixer.Sound.play(record)
                        pygame.mixer.music.stop()
                        pygame.time.delay(len_rec * 1100)  # kept as-is
                        return
            self.display.fill(WHITE)
            Tools.blit_one_line_at_center(
                "Um die Aufnahme abzuspielen, klicken Sie auf 'PLAY':",
                M_SIZE,
                DISPLAY_H_CENTER - MARGIN_H,
            )
            play_button = Button(
                HB,
                WB,
                DISPLAY_W_CENTER - (WB / 2),
                DISPLAY_H_CENTER + HB,
                "Arial",
                M_SIZE,
            )
            play_button.draw_button(self.display, "PLAY", WHITE, RED)
            pygame.display.update()
            self.clock.tick(60)

    def start_video(self, trial: pd.Series, text: str = "") -> bool:
        """
        Shows a PLAY screen and plays the video fullscreen once clicked.
        """
        path = stimuli_path + "video/"
        video = VideoFileClip(path + trial[-1], fps_source="fps").resize(
            (DISPLAY_WIDTH, DISPLAY_HEIGHT)
        )
        play_button: Optional[Button] = None
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        raise SystemExit
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        mouse = pygame.mouse.get_pos()
                        if play_button is not None and play_button.catch_click(
                            mouse, True
                        ):
                            video.preview(fullscreen=True)
                            video.close()
                            self.display = pygame.display.set_mode(
                                (0, 0), pygame.FULLSCREEN
                            )
                            return True
                self.display.fill(WHITE)
                text_task = "Um das Video zu starten, klicken Sie bitte auf 'PLAY':"
                Tools.blit_one_line_at_center(
                    text_task, M_SIZE, DISPLAY_H_CENTER - MARGIN_H / 2
                )
                ptext.draw(
                    text,
                    (MARGIN_W, MARGIN_H),
                    sysfontname="Arial",
                    fontsize=M_SIZE,
                    width=DISPLAY_WIDTH - MARGIN_W,
                    color=BLACK,
                )
                play_button = Button(
                    HB,
                    WB,
                    DISPLAY_W_CENTER - (WB / 2),
                    DISPLAY_H_CENTER + HB,
                    "Arial",
                    M_SIZE,
                )
                play_button.draw_button(self.display, "PLAY", WHITE, BLUE)
                pygame.display.update()
                self.clock.tick(60)
        finally:
            try:
                video.close()
            except Exception:
                pass

    def show_video(
        self,
        trial: pd.Series,
        repeat_after: bool = True,
        chooser=None,
    ) -> int:
        """
        Plays video possibly multiple times depending on participant choice.
        Returns: number of plays.
        """
        assert chooser is not None, "ChoiceScreens instance required"
        i = 0
        repeat = True
        while repeat:
            if repeat_after:
                self.start_video(trial)
                pygame.event.clear()
                r = chooser.repeat("Wollen Sie das Video noch einmal schauen?")
                i += 1
                if r == 1:
                    repeat = False
            else:
                pygame.event.clear()
                r = chooser.repeat(
                    "Wollen Sie das Video erneut schauen, "
                    "bevor Sie Ihre endgültige Entscheidung treffen?",
                    case="before",
                )
                i += 1
                if r == 1:
                    repeat = False
                else:
                    self.start_video(trial)
        return i

    def display_info(self, trial: pd.Series, mode: str = "B") -> bool:
        """
        Shows system prediction (and optionally certainty). Returns after 'Weiter'.
        """
        pygame.time.delay(300)
        values: List[str] = []
        keys: List[str] = []

        if trial[6] == 0:
            pred = "unauffällig"
            color = GREEN
        else:
            pred = "auffällig"
            color = RED
        values.append(pred)
        keys.append("System-Einschätzung: ")

        if mode == "C":
            values.append(trial[7])
            keys.append("Sicherheit der Systemdiagnose: ")

        values_txt = "\n\n".join(values)
        keys_txt = "\n\n".join(keys)

        weiter_button: Optional[Button] = None
        pygame.event.clear()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
                    mouse = pygame.mouse.get_pos()
                    if weiter_button is not None and weiter_button.catch_click(
                        mouse, True
                    ):
                        return True
            self.display.fill(WHITE)
            ptext.draw(
                keys_txt,
                (DISPLAY_W_CENTER - 6 * MARGIN_W, DISPLAY_H_CENTER - MARGIN_H),
                sysfontname="Arial",
                fontsize=M_SIZE,
                width=DISPLAY_WIDTH - MARGIN_W * 1.5,
                color=BLACK,
            )
            ptext.draw(
                values_txt,
                (DISPLAY_W_CENTER + MARGIN_W, DISPLAY_H_CENTER - MARGIN_H),
                sysfontname="Arial",
                fontsize=M_SIZE,
                width=DISPLAY_WIDTH - MARGIN_W * 1.5,
                color=color,
                bold=True,
            )
            weiter_button = Tools.draw_weiter(self.display)
            pygame.display.update()
            self.clock.tick(60)
