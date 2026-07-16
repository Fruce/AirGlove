# state.py
from config import DEFAULT_INVERT_H_SWIPE, DEFAULT_INVERT_V_SWIPE

X_SENS = 0.44
Y_SENS = 0.45
STABILITY = 7.0
SWIPE = 228

invert_horizontal_swipe = DEFAULT_INVERT_H_SWIPE
invert_vertical_swipe = DEFAULT_INVERT_V_SWIPE

CURSOR_SCALE = 1.2
CURSOR_COLOR = "#00e5ff"

running = False
ser = None

last_horizontal_swipe = 0
last_vertical_swipe = 0
freeze_mouse_until = 0