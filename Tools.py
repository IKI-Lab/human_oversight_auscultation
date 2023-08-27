import sys
from datetime import date
import pygame
import ptext
import pandas as pd

display_width = pygame.display.Info().current_w
display_height = pygame.display.Info().current_h
display_w_center = display_width / 2
display_h_center = display_height / 2
margin_w = display_width * 0.05
margin_h = display_height * 0.1

black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)
blue = (0, 0, 200)
lblue = (98, 98, 245)
green = (0, 200, 0)

xb = display_width*0.75
yb = display_height*0.85
wb = display_width*0.2
hb = display_height*0.085

fontname = "Arial"
s_size = 25
m_size = 45
l_size = 65
medium_font = pygame.font.SysFont(fontname, m_size)
small_font = pygame.font.SysFont(fontname, s_size)
big_font = pygame.font.SysFont(fontname, l_size)

size = hb
y = yb/2
x = display_width*0.125
clock = pygame.time.Clock()

def text_objects(text, font, color):
        textSurface = font.render(text, True, color)
        return textSurface, textSurface.get_rect()

def multiline(text, font, color):
    label = []
    for line in text:
        label.append(font.render(line, True, color))
    return label

def scale_buttons(xs, mouse):
    if xs[0] + size >= mouse[0] >= xs[0] and y + size >= mouse[1] >= y:
        return 1
    elif xs[1] + size >= mouse[0] >= xs[1] and y + size >= mouse[1] >= y:
        return 2
    elif xs[2] + size >= mouse[0] >= xs[2] and y + size >= mouse[1] >= y:
        return 3
    elif xs[3] + size >= mouse[0] >= xs[3] and y + size >= mouse[1] >= y:
        return 4
    elif xs[4] + size >= mouse[0] >= xs[4] and y + size >= mouse[1] >= y:
        return 5

def blit_scale(display, text):
    xs = []
    for i in range(0, 5):
        x_t = (size * 3.7 * i + size * 2)
        label = multiline(text[i].split("  ", 1), small_font, black)
        for line in range(len(label)):
            display.blit(label[line], ((x_t)-x/3.7, y * 1.3 + (line * size/2)))
        TextSurf2, TextRect2 = text_objects(str(i+1), medium_font, white)
        xs.append(x_t - x / 4)
        TextRect2.center = ((x_t/1.01), (y + (size / 2)))
        pygame.draw.rect(display, (20, 20, 245), ((x_t - x/4), y, size, size))
        display.blit(TextSurf2, TextRect2)
    return xs

def draw_weiter(display):
    button = Button(hb, wb, xb, yb + (hb/2), "Arial", 30)
    button.draw_button(display, "Weiter", white, blue)
    return button

def screen_with_text(display, text, pos, text_size, clock, title="", image=""):
    intro = True
    weiter_button = None
    pygame.event.clear()
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif (event.type==pygame.MOUSEBUTTONDOWN):
                mouse = pygame.mouse.get_pos()
                if weiter_button != None:
                    if weiter_button.catch_click(mouse, True):
                        return True
        display.fill(white)
        if title!="":
            ptext.draw(title, pos, sysfontname="Arial", fontsize=text_size*1.5,
                       width=display_width - margin_w * 1.5, color=black, bold=True)
            ptext.draw(text, (pos[0], pos[1]+text_size*1.5), sysfontname="Arial", fontsize=text_size,
                       width=display_width - margin_w * 1.5, color=black)
        else:
            ptext.draw(text, pos, sysfontname="Arial", fontsize=text_size,
                   width=display_width - margin_w*1.5, color=black)

        if image != "":
            imp = pygame.image.load(image).convert()
            imp = pygame.transform.smoothscale(imp, (display_width * 0.48, display_height * 0.5))
            display.blit(imp, (display_width*0.5, display_height*0.28))
        weiter_button = draw_weiter(display)
        pygame.display.update()
        clock.tick(60)

def screen_with_image(display, image):
    intro = True
    weiter_button = None
    pygame.event.clear()
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif (event.type == pygame.MOUSEBUTTONDOWN):
                mouse = pygame.mouse.get_pos()
                if weiter_button != None:
                    if weiter_button.catch_click(mouse, True):
                        return True
        display.fill(white)
        if image != "":
            imp = pygame.image.load(image).convert()
            imp = pygame.transform.smoothscale(imp, (display_width * 0.8, display_height * 0.8))
            display.blit(imp, (display_width * 0.05, display_height * 0.05))
        weiter_button = draw_weiter(display)
        pygame.display.update()
        clock.tick(60)


def text_field(display, q_text):
    # basic font for user typed
    base_font = small_font
    user_text = ''
    text = []
    pos = []

    # create rectangle
    border_rect = pygame.Rect(display_width * 0.097, display_height / 3.05,
                              display_width * 0.81, display_height * 0.51)
    field_rect = pygame.Rect(display_width * 0.1, display_height / 3,
                             display_width * 0.8, display_height * 0.5)
    x = field_rect.x + display_width * 0.02
    y = field_rect.y + display_height * 0.02
    input_rect = pygame.Rect(x, y, 5, 40)

    # color_active stores color(lightskyblue3) which
    # gets active when input box is clicked by user
    color_active = (240, 235, 235)

    # color_passive store color(chartreuse4) which is
    # color of input box.
    color_passive = (245, 245, 245)
    color = color_passive

    active = False
    cursor_on = True
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            # if user types QUIT then the screen will close
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                if xb + wb > mouse[0] > xb and yb + hb > mouse[1] > yb:
                    text.append(user_text)
                    res = " ".join(text)
                    print(res)
                    return res
                if field_rect.collidepoint(event.pos):
                    active = True
                else:
                    active = False

            if event.type == pygame.KEYDOWN:
                # Check for backspace
                if y >= field_rect.y + field_rect.h - display_height * 0.03:
                    cursor_on = False

                elif event.key == pygame.K_BACKSPACE:
                    # get text input from 0 to -1 i.e. end.
                        user_text = user_text[:-1]
                        if len(user_text) == 0 & len(text) > 0:
                            user_text = text[-1]
                            del text[-1]
                            x, y = pos[-1]
                            del pos[-1]

                elif event.key == pygame.K_RETURN:
                    text.append(user_text)
                    pos.append((x, y))
                    user_text = ""
                    y += small_font.get_height()
                    x = field_rect.x + display_width * 0.02

                elif small_font.size(user_text)[0] + display_width * 0.02 >= field_rect.w - display_width * 0.02:
                    text.append(user_text)
                    pos.append((x, y))
                    user_text = ""
                    y += small_font.get_height()
                    x = field_rect.x + display_width * 0.02

                # Unicode standard is used for string
                # formation
                else:
                    user_text += event.unicode

        # it will set background color of screen
        display.fill(white)

        TextSurf2, TextRect2 = text_objects(q_text,
                                            small_font, black)
        TextRect2.center = (display_width * 0.4, display_height / 5)
        display.blit(TextSurf2, TextRect2)

        if active:
            color = color_active
        else:
            color = color_passive

        # draw rectangle and argument passed which should
        # be on screen

        pygame.draw.rect(display, black,
                         border_rect)
        pygame.draw.rect(display, color,
                         field_rect)

        if cursor_on:
            pygame.draw.rect(display, lblue, input_rect)
        else:
            TextSurf2, TextRect2 = text_objects("Zeichenlimit erreicht",
                                                small_font, red)
            TextRect2.center = (display_width / 2, display_height / 3.5)
            display.blit(TextSurf2, TextRect2)

        for line in range(len(text)):
            text_line = base_font.render(text[line], True, black)
            display.blit(text_line, pos[line])

        # render at position stated in arguments
        text_surface = base_font.render(user_text, True, black)
        display.blit(text_surface, (x, y))

        # set width of textfield so that text cannot get
        # outside of user's text input
        input_rect.x = text_surface.get_width() + field_rect.x + display_width * 0.02
        input_rect.y = y

        draw_weiter(display)

        # display.flip() will update only a portion of the
        # screen to updated, not full area
        pygame.display.flip()

        # clock.tick(60) means that for every second at most
        # 60 frames should be passed.
        clock.tick(60)

def get_key(display, clock):
    text = "Enter the key and press 'Return': "
    # basic font for user typed
    base_font = small_font
    key = ''
    digits = [pygame.K_0, pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5,
              pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9]
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            # if user types QUIT then the screen will close
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    key = key[:-1]


                elif event.key == pygame.K_RETURN:
                    if int(key) < 36 and int(key) >= 0:
                        return int(key)
                    else:
                        key=""

                elif event.key in digits:
                    key += event.unicode

        # it will set background color of screen
        display.fill(white)


        text_surface1 = medium_font.render(text, True, black)
        display.blit(text_surface1, (display_width * 0.1, display_height / 2))


        text_surface = medium_font.render(key, True, black)
        display.blit(text_surface, (display_width * 0.7, display_height / 2))

        pygame.display.flip()
        clock.tick(60)

def set_filename(group, key):
    ID = group + str(key)
    return ID + "_" + str(date.today())

def set_group(key):
    if key % 2 == 0:
        group = "A"
    else:
        group = "B"
    return group

def generate_trial_dataset():
    col = ["seq","repeat", "opinion", "react_time","confidence",
           "repeat2", "opinion2", "react_time2", "confidence2", "use", "trust"]
    return pd.DataFrame(columns=col)


def text_size(text, fontsize):
    text_size = pygame.font.SysFont(fontname, fontsize).size(text)
    return text_size

def blit_one_line_at_center(text, size, y, x=0):
    t_size = text_size(text, size)
    ptext.draw(text, (display_w_center - (t_size[0]+x) / 2, y), sysfontname=fontname,
               fontsize=size, width=display_width - margin_w, color=black)

class Button:
    def __init__(self, height, width, x, y, font_name, font_size):
        self.h = height
        self.w = width
        self.x = x
        self.y = y
        self.fontname = font_name
        self.fontsize = font_size

    # displays button on the screen
    def draw_button(self, display, text, color_t, color_r, bold=True):
        pygame.draw.rect(display, color_r, (self.x, self.y, self.w, self.h))
        text_size = pygame.font.SysFont(self.fontname, self.fontsize).size(text)
        ptext.draw(text, (self.x + self.w/2 - text_size[0]/2, self.y + self.h/2 - text_size[1]/2), sysfontname=self.fontname, fontsize=self.fontsize,
                       width=self.w - self.w*0.1, color=color_t, bold=bold)

    # draw a group of buttons with constant distance
    def draw_group(self, display, text, distance, color_t, color_r, text_description=None, color_d=(0,0,0), bold=True):
        self.xs = []
        x_temp = self.x
        for i in range(0, len(text)):
            if isinstance(color_r, list):
                color = color_r[i]
            else:
                color = color_r
            self.xs.append(x_temp)
            self.x = x_temp
            self.draw_button(display, str(text[i]), color_t, color, bold=bold)
            if text_description != None:
                ptext.draw(str(text_description[i]), (self.x, self.y + self.h * 1.5), sysfontname=self.fontname,
                           fontsize=self.fontsize, width=self.w, color=color_d)
            x_temp += distance + self.w
        return self.xs

    # checks whether the click was inside the button area
    def catch_click(self, mouse, output):
        if self.x + self.w > mouse[0] > self.x and self.y + self.h > mouse[1] > self.y:
            return output

    def catch_click_group(self, mouse, xs):
        for x in xs:
            if x + self.w > mouse[0] > x and self.y + self.h > mouse[1] > self.y:
                return xs.index(x)
        return -1

