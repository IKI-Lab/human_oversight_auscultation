from moviepy.editor import *

from util.text_field import text_field

from .choice_screen import ChoiceScreens
from .instructions_screen import InstructionScreens
from .scale_screen import ScaleScreens
from .stimuli_player import StimuliPlayer


class Experiment:
    """
    Orchestrates the experiment flow: instruction screens, stimuli presentation,
    classification, confidence/trust/usefulness scales, and data collection.

    Parameters
    ----------
    display : pygame.Surface
        Fullscreen surface to draw on.
    clock : pygame.time.Clock
        Timing control for the render loop.
    trials : pandas.DataFrame
        Trials table (e.g., loaded from trials.csv).
    data : pandas.DataFrame
        Accumulated results; new rows are appended per trial.
    group : str
        Participant group, e.g. "A" or "B".
    """

    def __init__(self, display, clock, trials, data, group):
        self.trials = trials
        self.data = data
        self.display = display
        self.group = group
        self.clock = clock

        # Composition (no logic change; just organization)
        self.instructions = InstructionScreens(display, clock)
        self.choices = ChoiceScreens(display, clock)
        self.scales = ScaleScreens(display, clock)
        self.stimuli = StimuliPlayer(display, clock)

    # --- Instruction proxies (keep same method names) ---
    def welcome(self):
        self.instructions.welcome()

    def instruct(self):
        self.instructions.instruct()

    def instruct2(self):
        self.instructions.instruct2()

    def group_instruct(self, mode=""):
        self.instructions.group_instruct(mode)

    def instruct_probe(self):
        self.instructions.instruct_probe()

    def exp_break20(self):
        self.instructions.exp_break20()

    def exp_start(self):
        self.instructions.exp_start()

    # --- Choice / wait / thanks proxies ---
    def probe_end(self):
        return self.choices.probe_end()

    def repeat(self, text, case="after"):
        return self.choices.repeat(text, case)

    def classify(self):
        return self.choices.classify()

    def screen_wait(self):
        return self.choices.screen_wait()

    def thanks_screen(self):
        return self.choices.thanks_screen()

    # --- Scale proxies (names unchanged) ---
    def measure_confidence(self):
        return self.scales.measure_confidence()

    def measure_trust(self):
        return self.scales.measure_trust()

    def measure_usefullness(self):
        return self.scales.measure_usefullness()

    def measure_diff(self):
        return self.scales.measure_diff()

    # --- Stimuli / info proxies (keep signatures) ---
    def vignette(self, trial):
        return self.stimuli.vignette(trial)

    def play_record(self, trial):
        return self.stimuli.play_record(trial)

    def start_video(self, trial, text=""):
        return self.stimuli.start_video(trial, text)

    def show_video(self, trial, repeat_after=True):
        return self.stimuli.show_video(trial, repeat_after, chooser=self.choices)

    def display_info(self, trial, mode="B"):
        return self.stimuli.display_info(trial, mode)

    # --- Post-trial text prompts (unchanged logic) ---
    def after_trial(self, data):
        """
        Shows the relevant video(s) and collects open responses depending on group.
        Returns concatenated text or None.
        """
        q_text = (
            "Im Folgenden wird Ihnen eine Aufnahme gezeigt, bei der Sie Ihre Klassifikation "
            "(Auffällig vs. Unauffällig) nach der visualisierten Unterstützung durch das System geändert haben. "
            "Im Anschluss sollen Sie begründen, warum Sie an dieser Stelle Ihre Meinung geändert haben."
        )

        if self.group == "CAA":
            text1 = ""
            text2 = ""
            if len(data[data["case"] == 1]) > 0:
                seq = data[data["case"] == 1].iloc[0, 0]
                trial = self.trials[self.trials["seq"] == seq].iloc[0, :]
                q = "Sie haben Ihre Meinung trotz Systemempfehlung nicht geändert."
                self.start_video(trial, q)
                text1 = text_field(self.display, q + " Warum nicht?")
            if len(data[data["case"] == 2]) > 0:
                seq = data[data["case"] == 2].iloc[0, 0]
                trial = self.trials[self.trials["seq"] == seq].iloc[0, :]
                q = "Sie haben Ihre Meinung nach der System Empfehlung geändert."
                self.start_video(trial, q)
                text2 = text_field(self.display, q)
            return "1. \n" + text1 + "\n\n2. \n" + text2
        else:
            if len(data[data["case"] == 1]) > 0:
                seq = data[data["case"] == 1].iloc[0, 0]
                trial = self.trials[self.trials["seq"] == seq].iloc[0, :]
                self.start_video(trial, q_text)
                text = text_field(self.display, q_text)
                return "1. \n" + text

    def open_question(self):
        """Shows a multiline text field and returns the entered text."""
        return text_field(self.display, "Haben Sie Fragen, Anmerkungen zur Studie?")
