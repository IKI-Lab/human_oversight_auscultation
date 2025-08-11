import pygame

# --- Display & layout constants (computed at import) ---
pygame.init()
DISPLAY_WIDTH = pygame.display.Info().current_w
DISPLAY_HEIGHT = pygame.display.Info().current_h
DISPLAY_W_CENTER = DISPLAY_WIDTH / 2
DISPLAY_H_CENTER = DISPLAY_HEIGHT / 2
MARGIN_W = DISPLAY_WIDTH * 0.05
MARGIN_H = DISPLAY_HEIGHT * 0.1

# --- Colors ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 200)
LBLUE = (98, 98, 245)
GREEN = (0, 200, 0)

# --- Buttons geometry ---
XB = DISPLAY_WIDTH * 0.75
YB = DISPLAY_HEIGHT * 0.85
WB = DISPLAY_WIDTH * 0.2
HB = DISPLAY_HEIGHT * 0.085

# --- Fonts ---
FONTNAME = "Arial"
S_SIZE = 25
M_SIZE = 45
L_SIZE = 65
MEDIUM_FONT = pygame.font.SysFont(FONTNAME, M_SIZE)
SMALL_FONT = pygame.font.SysFont(FONTNAME, S_SIZE)
BIG_FONT = pygame.font.SysFont(FONTNAME, L_SIZE)

# --- Shared timing/state (same semantics as your original) ---
SIZE = HB
Y = YB / 2
X = DISPLAY_WIDTH * 0.125
CLOCK = pygame.time.Clock()

# --- Project paths ---
PATH = "../"
