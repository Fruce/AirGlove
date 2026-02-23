# gui/app.py
import atexit
import customtkinter as ctk

import state
import cursor_overlay
from cursor_overlay import restore_system_cursor

from gui.menu import MenuScreen
from gui.settings import SettingsScreen
from gui.credits import CreditsScreen

from utils import resource_path

def start_app():
    ctk.set_appearance_mode("dark")

    app = ctk.CTk()
    app.iconbitmap(resource_path("assets/AG+.ico"))
    
    app.title("AirGlove v1.0.0")

    # Step 1: ask for size
    app.geometry("520x650")
    app.resizable(False, False)

    # Step 2: force Tk to calculate final window size
    app.update_idletasks()

    # Step 3: center using REAL size
    win_w = app.winfo_width()
    win_h = app.winfo_height()

    screen_w = app.winfo_screenwidth()
    screen_h = app.winfo_screenheight()

    x = (screen_w - win_w) // 2
    y = (screen_h - win_h) // 2

    app.geometry(f"+{x}+{y-60}")

    # ---- rest of your code unchanged ----
    cursor_overlay.init_overlay(app)
    atexit.register(restore_system_cursor)

    screens = {}

    def show(name):
        screens[name].tkraise()

    screens["menu"] = MenuScreen(app, show)
    screens["settings"] = SettingsScreen(app, show)
    screens["credits"] = CreditsScreen(app, show)

    def cleanup_and_exit():
        try:
            state.running = False
            if state.ser:
                state.ser.close()
                state.ser = None
            try:
                cursor_overlay.overlay.withdraw()
            except Exception:
                pass
            restore_system_cursor()
        finally:
            app.destroy()

    app.protocol("WM_DELETE_WINDOW", cleanup_and_exit)

    show("menu")
    
    app.mainloop()