import pygame
from moviepy.editor import *
import Tools
from Tools import display_width, display_height, display_w_center, display_h_center, \
    margin_w, margin_h, black, white, red, green, blue, m_size, s_size, l_size, hb, wb
import ptext
import os, pandas as pd


PATH = os.path.dirname(os.path.abspath("exp1")) + "/"
pygame.init()
stimuli_path = PATH + "stimuli/"
names = pd.read_csv(PATH + "namen.csv", sep=";")


class Experiment:
    def __init__(self, display, clock, trials, data, group):
        self.trials = trials
        self.data = data
        self.display = display
        self.group = group
        self.clock = clock

    def welcome(self):
        """
        - der erste Bildschirm
        :return:
        """
        instructions = "Herzlich Willkommen zu diesem Experiment zur digitalen Auskultation!\n\n" \
                       "Im Folgenden werden Sie verschiedene Fragebögen und Aufgaben erhalten.\n\n" \
                       "Die Instruktionen erhalten Sie alle hier am Computer.\n\n" \
                       "Bei Fragen wenden Sie sich bitte an die Versuchsleitung."

        Tools.screen_with_text(self.display, instructions, (display_w_center-display_w_center/1.8
                                                            , display_h_center-margin_h),
                               s_size, self.clock)

    def instruct(self):
        """
        Ein Bildschirm, der die Instruktionen aus einer Textdatei liest und zeigt. Alle weitere Funktionen,
        die Prefix "instruct" haben, sind eine Modifizierung von dieser Funktion
        :return:
        """
        with open('txt/instructions_intro') as f:
            lines = f.readlines()
        instructions = "".join(lines)
        split = instructions.split('\n\n\n', 4)
        title1 = split[0]
        text1 = split[1]
        Tools.screen_with_text(self.display, text1, (margin_w, margin_h*1.3), s_size,
                               self.clock, title=title1)

    def instruct2(self):
        image = "txt/systeminfo.png"
        Tools.screen_with_image(self.display, image)

        with open('txt/instructions_spectr2') as f:
            lines = f.readlines()
        instructions = "".join(lines)
        split = instructions.split('\n', 1)
        title2 = split[0]
        text2 = split[1]
        Tools.screen_with_text(self.display, text2, (margin_w, margin_h * 1.3), s_size,
                               self.clock, title=title2)


    def group_instruct(self, mode=""):
        if mode=="A":
            source = 'txt/probe_a'
        else:
            source = 'txt/probe_b'
        with open(source) as f:
            lines = f.readlines()
            lines = "".join(lines)
            split = lines.split("\n\n\n", 1)
            title = split[0]
            instructions = split[1]
            Tools.screen_with_text(self.display, instructions, (margin_w, margin_h * 1.3), s_size,
                               self.clock, title=title)
        source = 'txt/probe_2'
        with open(source) as f:
            lines = f.readlines()
            lines = "".join(lines)
            split = lines.split("\n\n\n", 1)
            title = split[0]
            instructions = split[1]
            Tools.screen_with_text(self.display, instructions, (margin_w, margin_h * 1.3), s_size,
                                   self.clock, title=title)


    def instruct_probe(self):
        path = "probe_a"
        with open('txt/'+path) as f:
            lines = f.readlines()
        instructions = "".join(lines)
        split = instructions.split('\n', 1)
        title = split[0]
        text = split[1]
        Tools.screen_with_text(self.display, text, (margin_w, margin_h),
                               s_size, self.clock, title=title)

    def probe_end(self):
        """
        Ein Bildschirm, wo abgefragt wird, ob der Proband den Probedurchlauf noch ein mal machen will
        :return:
        """
        text = "Wollen Sie den Probedurchlauf erneut starten?"
        intro = True
        clf_buttons = None
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if clf_buttons != None:
                        ind = clf_buttons.catch_click_group(mouse, xs)
                        if ind != -1:
                            return ind
            self.display.fill(white)
            Tools.blit_one_line_at_center(
                text, m_size,
                display_h_center - margin_h
            )
            labels = ['Erneut üben', 'Experiment starten']
            clf_buttons = Tools.Button(
                hb, wb*1.3, display_w_center / 2 - wb/2.5,
                display_h_center + margin_h, "Arial", s_size
            )
            xs = clf_buttons.draw_group(
                self.display, labels,
                display_width / 8, white, [blue, blue]
            )
            pygame.display.update()
            self.clock.tick(60)

    def repeat(self, text, case="after"):
        """
        ein Bildschirm, der abfragt, ob der Proband noch mal das Video schauen will
        :param text: Formulierung der Frage
        :param case: str = [before", "after"] : wird die Frage "before" or "after" Video angezeigt.
        :return:
        """
        intro=True
        clf_buttons=None
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.MOUSEBUTTONUP):
                    mouse = pygame.mouse.get_pos()
                    if clf_buttons != None:
                        ind = clf_buttons.catch_click_group(mouse, xs)
                        if ind != -1:
                            pygame.event.clear()
                            return ind
            self.display.fill(white)
            if case=="after":
                Tools.blit_one_line_at_center(text, m_size, display_h_center - margin_h)
            else:
                ptext.draw(text, (margin_w*1.5, display_h_center - margin_h*2), sysfontname="Arial", fontsize=m_size,
                           width=display_width - margin_w, color=black)
            labels = ["Ja", "Nein"]
            clf_buttons = Tools.Button(hb, wb, display_w_center / 2, display_h_center + margin_h, "Arial", s_size)
            xs = clf_buttons.draw_group(self.display, labels, display_width / 8, white, [blue, blue])
            pygame.display.update()
            self.clock.tick(60)

    def exp_break20(self):
        with open('txt/breakafter20') as f:
            lines = f.readlines()
        instructions = "".join(lines)
        Tools.screen_with_text(self.display, instructions, (margin_w, margin_h * 2.5), s_size , self.clock)

    def exp_start(self):
        with open('txt/post_example_instructions') as f:
            lines = f.readlines()
        instructions = "".join(lines)
        Tools.screen_with_text(self.display, instructions, (margin_w, margin_h * 2.5), s_size , self.clock)


    def vignette(self, trial):
        """
        hier wird die Vignette konstruiert
        :param trial: list() - eine Zeile von trials.csv als Liste
        :return:
        """
        vignette = "Die folgende Aufnahme präsentiert:\n\n"
        vignette += trial[1]
        Tools.screen_with_text(self.display, vignette, (margin_w, display_h_center-margin_h), s_size, self.clock)


    def play_record(self, trial):
        """
        hier wird ein Bildschirm konstruiert, auf Dem ein Text sowie eine Play-Button angezeigt werden.
        Nachdem die Button betätigt wird, wird eine Audio-Aufnahme gespielt.
        :param trial: list() - eine Zeile von trials.csv als Liste
        :return:
        """
        record = pygame.mixer.Sound(stimuli_path + "audio/" + trial[2])
        intro = True
        play_button = None
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if play_button != None:
                        if play_button.catch_click(mouse, True):
                            len_rec = int(record.get_length())
                            pygame.mixer.Sound.play(record)
                            pygame.mixer.music.stop()
                            # wait for x secs till audio stops
                            pygame.time.delay(len_rec * 1100)
                            intro = False
            self.display.fill(white)
            Tools.blit_one_line_at_center("Um die Aufnahme abzuspielen, klicken Sie auf 'PLAY':", m_size,
                                          display_h_center - margin_h)
            play_button = Tools.Button(hb, wb, display_w_center - (wb / 2), display_h_center + hb, "Arial", m_size)
            play_button.draw_button(self.display, "PLAY", white, red)

            pygame.display.update()
            self.clock.tick(60)


    def classify(self):
        """
        displays screen with the sentence "Klassifizieren Sie bitte die Aufnahme"
        & two buttons "Auffällig" und "Unauffällig".
        :return: [1 or 0, float] : 1 = Auffällig or 0 = Unauffällig & the reaction time

        """
        pygame.time.delay(150)
        pygame.mouse.set_pos((display_w_center, display_h_center))
        start = pygame.time.get_ticks()
        clf_buttons = None
        intro = True
        pygame.event.clear()
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if clf_buttons != None:
                        ind = clf_buttons.catch_click_group(mouse, xs)
                        if ind != -1:
                            time = (pygame.time.get_ticks() - start) / 1000
                            pygame.event.clear()
                            pygame.time.delay(50)
                            return ind, time
            self.display.fill(white)
            Tools.blit_one_line_at_center("Klassifizieren Sie bitte die Aufnahme:", m_size, display_h_center - margin_h)
            labels = ["Unauffällig", "Auffällig"]
            clf_buttons = Tools.Button(hb, wb, display_w_center / 2, display_h_center + margin_h, "Arial", s_size)
            xs = clf_buttons.draw_group(self.display, labels, display_width / 8, white, [green, red])

            pygame.display.update()
            self.clock.tick(60)

    def measure_confidence(self):
        """
        ein Bildschirm mit einer Skala und einer Frage. Die Frage wird in 'text' definiert.
        Die Skala-Werte in 'scale_text'.
        :return: int : das Ergebnis als Index des ausgewählten Elements in 'scale_text'
        """
        pygame.time.delay(100)
        intro = True
        xs = None
        pygame.mouse.set_pos((display_w_center, display_height - 2*margin_h))
        pygame.event.clear()
        while intro:
            for event in pygame.event.get():
                if (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if xs != None:
                        result = Tools.scale_buttons(xs, mouse)
                        if result != None:
                            return result

            self.display.fill(white)
            text = "Wie sicher sind Sie sich in Hinblick auf den festgelegten Befund?"
            Tools.blit_one_line_at_center(text, m_size, display_h_center - 3 * margin_h, x=-margin_w/2)
            scale_text = ["Gar nicht  sicher - ich rate", "Nicht sehr  sicher", "Einigermaßen  sicher", "Ziemlich  sicher",
                          "Vollkommen  sicher"]
            xs = Tools.blit_scale(self.display, scale_text)
            pygame.display.update()
            self.clock.tick(60)

    def measure_trust(self):
        """
        ein Bildschirm mit einer Skala und einer Frage. Die Frage wird in 'text' definiert.
        Die Skala-Werte in 'scale_text'.
        :return: int : das Ergebnis als Index des ausgewählten Elements in 'scale_text'
        """
        pygame.time.delay(100)
        intro = True
        xs = None
        pygame.mouse.set_pos((display_w_center, display_height - 2*margin_h))
        pygame.event.clear()
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if xs != None:
                        result = Tools.scale_buttons(xs, mouse)
                        if result != None:
                            return result

            self.display.fill(white)
            text = "Ich vertraue dem System."
            Tools.blit_one_line_at_center(text, m_size, display_h_center - 3*margin_h)
            scale_text = ["Stimme gar  nicht zu", "Stimme eher  nicht zu", "Neutral", "Stimme eher  zu",
                          "Stimme  vollkommen zu"]
            xs = Tools.blit_scale(self.display, scale_text)

            pygame.display.update()
            self.clock.tick(60)

    def measure_usefullness(self):
        """
        ein Bildschirm mit einer Skala und einer Frage. Die Frage wird in 'text' definiert.
        Die Skala-Werte in 'scale_text'.
        :return: int : das Ergebnis als Index des ausgewählten Elements in 'scale_text'
        """
        pygame.time.delay(100)
        intro = True
        xs = None
        pygame.mouse.set_pos((display_w_center, display_height - margin_h))
        pygame.event.clear()
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if xs != None:
                        result = Tools.scale_buttons(xs, mouse)
                        if result != None:
                            return result

            self.display.fill(white)
            text = "Ich finde das System für diese Aufgabe sehr nützlich."
            Tools.blit_one_line_at_center(text, m_size, display_h_center -3* margin_h)
            scale_text = ["Stimme gar  nicht zu", "Stimme eher  nicht zu", "Neutral", "Stimme eher  zu",
                          "Stimme  vollkommen zu"]
            xs = Tools.blit_scale(self.display, scale_text)
            pygame.display.update()
            self.clock.tick(60)

    def measure_diff(self):
        """
        ein Bildschirm mit einer Skala und einer Frage. Die Frage wird in 'text' definiert.
        Die Skala-Werte in 'scale_text'.
        :return: int : das Ergebnis als Index des ausgewählten Elements in 'scale_text'
        """
        pygame.time.delay(100)
        intro = True
        xs = None
        pygame.mouse.set_pos((display_w_center, display_height - margin_h))
        pygame.event.clear()
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if xs != None:
                        result = Tools.scale_buttons(xs, mouse)
                        if result != None:
                            return result

            self.display.fill(white)
            text = "Geben Sie bitte an, wie schwierig diese Aufgabe für Sie war."
            Tools.blit_one_line_at_center(text, m_size, display_h_center - 3* margin_h)
            scale_text = ["sehr  leicht", "eher  leicht", "mittel  schwierig", "eher  schwierig", "sehr  schwierig"]
            xs = Tools.blit_scale(self.display, scale_text)
            pygame.display.update()
            self.clock.tick(60)

    def start_video(self, trial, text=""):
        """
        hier wird ein Bildschirm konstruiert, auf Dem ein Text sowie eine Play-Button angezeigt werden.
        Nachdem die Button betätigt wird, wird eine Video-Aufnahme gespielt.
        :param trial: list() - eine Zeile von trials.csv als Liste
        :return:
        """
        path = stimuli_path + "video/"
        print(trial)
        video = VideoFileClip(path + trial[-1], fps_source="fps")
        video = video.resize((display_width, display_height))
        intro = True
        play_button = None
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type == pygame.MOUSEBUTTONDOWN):
                    mouse = pygame.mouse.get_pos()
                    if play_button != None:
                        if play_button.catch_click(mouse, True):
                            video.preview(fullscreen=True)
                            video.close()
                            self.display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                            return True

            self.display.fill(white)
            text_task = "Um das Video zu starten, klicken Sie bitte auf 'PLAY':"
            Tools.blit_one_line_at_center(text_task, m_size, display_h_center - margin_h/2)
            ptext.draw(text, (margin_w, margin_h), sysfontname="Arial", fontsize=m_size,
                       width=display_width - margin_w, color=black)
            play_button = Tools.Button(hb, wb, display_w_center - (wb / 2), display_h_center + hb, "Arial", m_size)
            play_button.draw_button(self.display, "PLAY", white, blue)
            pygame.display.update()
            self.clock.tick(60)

    def show_video(self, trial, repeat_after=True):
        """
        ein Bildschirm, der aus 2 Bildschirme besteht. Ein mal wird abgefragt, ob das Video
        noch ein mal abgespielt werden soll. Und bei 'ja' wird das Video gestartet.
        :param trial: list() - eine Zeile von trials.csv als Liste
        :param repeat_after: True - gefragt wird nach dem Video, False - gefragt wird vor dem Video
        :return: int : wie oft wurde das Video abgespielt
        """
        repeat = True
        i = 0
        while repeat:
            if repeat_after:
                self.start_video(trial)
                pygame.event.clear()
                r = self.repeat("Wollen Sie das Video noch einmal schauen?")
                i += 1
                if r == 1:
                    repeat=False
            else:
                pygame.event.clear()
                r = self.repeat("Wollen Sie das Video erneut schauen, "
                                "bevor Sie Ihre endgültige Entscheidung treffen?", case="before")
                i += 1
                if r == 1:
                    repeat = False
                else:
                    self.start_video(trial)
        return i

    def display_info(self, trial, mode="B"):
        """
        Systemwerte werden hier angezeigt.
        :param trial: list() - eine Zeile von trials.csv als Liste
        :param mode: str : Probandengruppe oder Block
        :return:
        """
        pygame.time.delay(300)
        values = []
        keys = []
        if trial[6] == 0:
            pred = "unauffällig"
            color = green
        else:
            pred = "auffällig"
            color = red
        values.append(pred)
        keys.append("System-Einschätzung: ")

        if mode == "C":
            values.append(trial[7])
            keys.append("Sicherheit der Systemdiagnose: ")

        values = "\n\n".join(values)
        keys = "\n\n".join(keys)
        intro = True
        weiter_button = None
        pygame.event.clear()
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif (event.type in [pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP]):
                    mouse = pygame.mouse.get_pos()
                    if weiter_button != None:
                        if weiter_button.catch_click(mouse, True):
                            return True
            self.display.fill(white)
            ptext.draw(keys, (display_w_center-6*margin_w, display_h_center-margin_h), sysfontname="Arial", fontsize=m_size,
                       width=display_width - margin_w * 1.5, color=black)
            ptext.draw(values, (display_w_center+margin_w, display_h_center-margin_h), sysfontname="Arial", fontsize=m_size,
                       width=display_width - margin_w * 1.5, color=color, bold=True)
            weiter_button = Tools.draw_weiter(self.display)
            pygame.display.update()
            self.clock.tick(60)

    def screen_wait(self):
        """
        Ein Wait-Screen, der mit einem Space-Key abgebrochen werden kann
        :return:
        """
        intro = True
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return None
            self.display.fill(white)
            Tools.blit_one_line_at_center("Bitte wenden Sie sich an den Versuchsleiter", m_size,
                                          display_h_center - margin_h)
            pygame.display.update()
            self.clock.tick(60)

    # vignette before video
    # bug - empty 1 list
    def after_trial(self, data):
        text = ""
        q_text = "Im Folgenden wird Ihnen eine Aufnahme gezeigt, bei der Sie Ihre Klassifikation (Auffällig vs. Unauffällig) nach der visualisierten Unterstützung durch das System geändert haben. Im Anschluss sollen Sie begründen, warum Sie an dieser Stelle Ihre Meinung geändert haben."

        if self.group == "CAA":
            text1 = ""
            text2 = ""
            if len(data[data["case"] == 1]) > 0:
                seq = data[data["case"] == 1].iloc[0, 0]
                trial = self.trials[self.trials["seq"] == seq].iloc[0, :]
                q_text = "Sie haben Ihre Meinung trotz Systemempfehlung nicht geändert."
                self.start_video(trial, q_text)
                text1 = Tools.text_field(self.display, q_text + " Warum nicht?")
            if len(data[data["case"] == 2]) > 0:
                seq = data[data["case"] == 2].iloc[0, 0]
                trial = self.trials[self.trials["seq"] == seq].iloc[0, :]
                q_text = "Sie haben Ihre Meinung nach der System Empfehlung geändert."
                self.start_video(trial, q_text)
                text2 = Tools.text_field(self.display, q_text)
            return "1. \n" + text1 + "\n\n2. \n" + text2

        else:
            if len(data[data["case"] == 1]) > 0:
                seq = data[data["case"] == 1].iloc[0, 0]
                trial = self.trials[self.trials["seq"] == seq].iloc[0, :]
                self.start_video(trial, q_text)
                text = Tools.text_field(self.display, q_text)
                return "1. \n" + text



    def open_question(self):
        """
        ein Bildschirm mit einem Textfield wird erzeugt.
        :return:
        """
        text = Tools.text_field(self.display, "Haben Sie Fragen, Anmerkungen zur Studie?")
        return text

    def thanks_screen(self):
        intro = True
        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return None
            self.display.fill(white)
            Tools.blit_one_line_at_center("Vielen Dank für Ihre Teilnahme!", m_size, display_h_center - margin_h)
            Tools.blit_one_line_at_center("Drücken Sie die Leertaste, um das Experiment zu beenden.", m_size,
                                          display_h_center + margin_h)
            pygame.display.update()
            self.clock.tick(60)


