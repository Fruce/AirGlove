# gui.py

import tkinter as tk
from tkinter import colorchooser
import serial
import time

import state
from config import *

import cursor_overlay
from cursor_overlay import (
    set_invisible_system_cursor,
    restore_system_cursor,
    update_cursor,
    init_overlay
)
from serial_worker import start_serial


def start_gui(root):
    
    # Initialize overlay AFTER root exists
    init_overlay(root)

    root.title("AirMouse v1.0.0")
    root.geometry("540x600")
    root.resizable(False, False)
    root.configure(bg=BG)

    menu = tk.Frame(root, bg=BG)
    settings = tk.Frame(root, bg=BG)

    for f in (menu, settings):
        f.place(relwidth=1, relheight=1)

    def show(frame):
        frame.tkraise()

    # ================= MAIN MENU =================

    card = tk.Frame(menu, bg=CARD, padx=70, pady=70)
    card.place(relx=0.5, rely=0.5, anchor="center")

    # ----- App Heading -----
    tk.Label(
        card,
        text="AirMouse v1.0.0",
        font=("Segoe UI", 20, "bold"),
        fg=TEXT,
        bg=CARD
    ).pack(pady=(0, 10))

    status_label = tk.Label(
        card,
        text="● Disconnected",
        fg=RED,
        bg=CARD,
        font=("Segoe UI", 11, "bold")
    )
    status_label.pack(pady=(0, 20))

    def set_status(on):
        status_label.config(
            text="● Connected" if on else "● Disconnected",
            fg=GREEN if on else RED
        )

    def btn(text, cmd, glow_color):
        normal_font = ("Segoe UI", 11, "bold")
        hover_font = ("Segoe UI", 13, "bold")
    
        b = tk.Button(
            card,
            text=text,
            command=cmd,
            bg=BTN,
            fg=TEXT,
            activebackground=BTN,
            activeforeground=glow_color,
            font=normal_font,
            relief="flat",
            width=22,          # already fixed
            height=2,          # ✅ FIX: lock vertical size
            borderwidth=0
        )
    
        def on_enter(_):
            b.config(
                fg=glow_color,
                font=hover_font
            )
    
        def on_leave(_):
            b.config(
                fg=TEXT,
                font=normal_font
            )
    
        b.bind("<Enter>", on_enter)
        b.bind("<Leave>", on_leave)
    
        b.pack(pady=6)

    # ================= CONNECT / DISCONNECT =================

    def connect():
        if state.running:
            return
        try:
            state.ser = serial.Serial(
                PORT, BAUD, timeout=1,
                dsrdtr=False, rtscts=False
            )
            state.ser.setDTR(False)
            state.ser.setRTS(False)
            time.sleep(0.5)

            state.running = True
            start_serial()

            set_invisible_system_cursor()
            
            cursor_overlay.overlay.deiconify()
            update_cursor()
            
            set_status(True)
        except Exception:
            set_status(False)

    def disconnect():
        state.running = False

        if state.ser:
            state.ser.close()
            state.ser = None

        # Hide custom cursor overlay
        cursor_overlay.overlay.withdraw()
        restore_system_cursor()
        set_status(False)

    btn("Connect", connect, GLOW_GREEN)
    btn("Disconnect", disconnect, GLOW_RED)
    btn("Settings", lambda: show(settings), GLOW_GOLD)
    btn("Quit", root.destroy, GLOW_DARK_RED)

    # ================= SETTINGS PAGE =================

    tk.Label(
        settings,
        text="Settings",
        font=FONT_TITLE,
        fg=TEXT,
        bg=BG
    ).pack(pady=20)

    panel = tk.Frame(settings, bg=CARD, padx=25, pady=25)
    panel.pack(padx=20)

    def make_control(row, label, from_, to_, initial, fmt="{:.2f}", step=STEP):
        tk.Label(
            panel,
            text=label,
            fg=SUBTEXT,
            bg=CARD,
            font=FONT_TEXT
        ).grid(row=row * 2, column=0, columnspan=5, sticky="w", pady=(6, 2))

        value = tk.StringVar(value=fmt.format(initial))

        slider = tk.Scale(
            panel,
            from_=from_,
            to=to_,
            orient=tk.HORIZONTAL,
            resolution=step,
            length=260,
            showvalue=False,
            bg=CARD,
            troughcolor=BTN,
            highlightthickness=0
        )
        slider.set(initial)
        slider.config(command=lambda v: value.set(fmt.format(float(v))))

        tk.Button(
            panel,
            text="−",
            width=3,
            command=lambda: slider.set(slider.get() - step),
            bg=BTN,
            fg=TEXT,
            relief="flat"
        ).grid(row=row * 2 + 1, column=0)

        slider.grid(row=row * 2 + 1, column=1, padx=6)

        tk.Button(
            panel,
            text="+",
            width=3,
            command=lambda: slider.set(slider.get() + step),
            bg=BTN,
            fg=TEXT,
            relief="flat"
        ).grid(row=row * 2 + 1, column=2)

        tk.Label(
            panel,
            textvariable=value,
            font=FONT_MONO,
            fg=ACCENT,
            bg=CARD,
            width=6,
            anchor="e"
        ).grid(row=row * 2 + 1, column=3, padx=6)

        return slider

    x_slider = make_control(0, "X Sensitivity", 0.1, 3.0, DEFAULT_X)
    y_slider = make_control(1, "Y Sensitivity", 0.1, 3.0, DEFAULT_Y)
    dead_slider = make_control(2, "Dead Zone", 0, 50, DEFAULT_DEAD, "{:.1f}")
    swipe_slider = make_control(3, "Swipe Threshold", 50, 500, DEFAULT_SWIPE, "{:.0f}", 1)

    # -------- Cursor Settings --------

    tk.Label(
        panel,
        text="Cursor Size",
        fg=SUBTEXT,
        bg=CARD
    ).grid(row=8, column=0, sticky="w")

    cursor_slider = tk.Scale(
        panel,
        from_=0.6,
        to=2.5,
        resolution=0.1,
        orient=tk.HORIZONTAL,
        bg=CARD,
        fg=ACCENT,                 # value text color
        troughcolor=BTN,
        highlightthickness=0,
        command=lambda v: setattr(state, "CURSOR_SCALE", float(v))
    )
    cursor_slider.set(DEFAULT_CURSOR_SCALE)
    cursor_slider.grid(row=9, column=0, columnspan=4, sticky="we")

    def choose_color():
        c = colorchooser.askcolor()[1]
        if c:
            state.CURSOR_COLOR = c

    tk.Button(
        panel,
        text="Change Cursor Color",
        command=choose_color,
        bg=BTN,
        fg=TEXT,
        relief="flat"
    ).grid(row=10, column=0, columnspan=4, pady=10)

    # -------- Bottom Bar --------

    bottom = tk.Frame(settings, bg=BG)
    bottom.place(relx=0, rely=1, relwidth=1, anchor="sw", height=70)

    def restore_defaults():
        x_slider.set(DEFAULT_X)
        y_slider.set(DEFAULT_Y)
        dead_slider.set(DEFAULT_DEAD)
        swipe_slider.set(DEFAULT_SWIPE)
        cursor_slider.set(DEFAULT_CURSOR_SCALE)

        state.CURSOR_COLOR = DEFAULT_CURSOR_COLOR

    tk.Button(
        bottom,
        text="Back",
        bg=BTN,
        fg=TEXT,
        font=FONT_BTN,
        relief="flat",
        width=12,
        command=lambda: show(menu)
    ).pack(side="left", padx=40)

    tk.Button(
        bottom,
        text="Restore Defaults",
        bg=BTN,
        fg=TEXT,
        font=FONT_BTN,
        relief="flat",
        width=18,
        command=restore_defaults
    ).pack(side="right", padx=40)

    def update_values():
        state.X_SENS = x_slider.get()
        state.Y_SENS = y_slider.get()
        state.DEAD = dead_slider.get()
        state.SWIPE = swipe_slider.get()
        root.after(30, update_values)

    update_values()
    show(menu)
    root.mainloop()