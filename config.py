# config.py
from utils import find_glove

#PORT = find_glove() #COM3
BAUD = 115200

DEFAULT_X = 0.44
DEFAULT_Y = 0.45
DEFAULT_STABILITY = 7.0
DEFAULT_SWIPE = 228

DEFAULT_INVERT_H_SWIPE = False
DEFAULT_INVERT_V_SWIPE = False

DEFAULT_CURSOR_SCALE = 1.2
DEFAULT_CURSOR_COLOR = "#00e5ff"

STEP = 0.01

SWIPE_COOLDOWN = 0.35
FREEZE_TIME = 0.25

# ---- THEME ----
BG = "#0f1115"
CARD = "#171a21"
BTN = "#222632"
BTN_HOVER = "#2b3040"
ACCENT = "#4cc9f0"
TEXT = "#e6e6eb"
SUBTEXT = "#9aa0b3"
GREEN = "#2ecc71"
RED = "#e74c3c"

GLOW_GREEN = "#2ecc71"
GLOW_RED = "#e74c3c"
GLOW_DARK_RED = "#c0392b"
GLOW_GOLD = "#f1c40f"

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_BTN = ("Segoe UI", 11, "bold")
FONT_TEXT = ("Segoe UI", 10)
FONT_MONO = ("Consolas", 10)