# cursor_overlay.py

import ctypes
import atexit
import tkinter as tk
from config import DEFAULT_CURSOR_COLOR
import state

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

OCR_NORMAL = 32512
SPI_SETCURSORS = 0x0057

def set_invisible_system_cursor():
    AND = (ctypes.c_ubyte * 1)(0x00)
    XOR = (ctypes.c_ubyte * 1)(0x00)
    hcursor = user32.CreateCursor(None, 0, 0, 1, 1, AND, XOR)
    user32.SetSystemCursor(hcursor, OCR_NORMAL)

def restore_system_cursor():
    user32.SystemParametersInfoW(SPI_SETCURSORS, 0, None, 0)

@ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_uint)
def console_handler(ctrl_type):
    restore_system_cursor()
    return False

kernel32.SetConsoleCtrlHandler(console_handler, True)
atexit.register(restore_system_cursor)

# ---------- Overlay window ----------
overlay = None
canvas = None
cursor_shape = None

ARROW_POINTS = [
    (0, 0), (0, 18), (5, 14), (9, 24),
    (12, 23), (8, 13), (14, 13)
]

class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

def get_cursor_pos():
    pt = POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y

def init_overlay(root):
    global overlay, canvas, cursor_shape

    overlay = tk.Toplevel(root)
    overlay.withdraw()
    overlay.overrideredirect(True)
    overlay.attributes("-topmost", True)
    overlay.attributes("-transparentcolor", "black")
    overlay.config(bg="black", cursor="none")

    w = overlay.winfo_screenwidth()
    h = overlay.winfo_screenheight()
    overlay.geometry(f"{w}x{h}+0+0")

    GWL_EXSTYLE = -20
    WS_EX_LAYERED = 0x00080000
    WS_EX_TRANSPARENT = 0x00000020

    hwnd = user32.GetParent(overlay.winfo_id())
    styles = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    user32.SetWindowLongW(hwnd, GWL_EXSTYLE, styles | WS_EX_LAYERED | WS_EX_TRANSPARENT)

    canvas = tk.Canvas(overlay, bg="black", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    cursor_shape = canvas.create_polygon(0, 0, fill=state.CURSOR_COLOR, outline="black")

def update_cursor():
    if not state.running:
        return

    x, y = get_cursor_pos()
    pts = []
    for px, py in ARROW_POINTS:
        pts.extend((x + px * state.CURSOR_SCALE, y + py * state.CURSOR_SCALE))

    canvas.coords(cursor_shape, *pts)
    canvas.itemconfig(cursor_shape, fill=state.CURSOR_COLOR)
    overlay.after(1, update_cursor)