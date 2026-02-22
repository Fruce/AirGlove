# gui/menu.py
import time
import serial
import customtkinter as ctk

import state
from config import *
import cursor_overlay
from serial_worker import start_serial
from cursor_overlay import (
    set_invisible_system_cursor,
    restore_system_cursor,
    update_cursor,
)

from .sci_button import SciFiButton


class MenuScreen(ctk.CTkFrame):
    def __init__(self, app, show):
        super().__init__(app, fg_color="#0b0f14")
        self.place(relwidth=1, relheight=1)

        # ---------- MAIN CENTER CONTAINER ----------
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(expand=True)

        # top breathing space
        ctk.CTkFrame(container, height=40, fg_color="transparent").pack()

        # ---------- TITLE ----------
        ctk.CTkLabel(
            container,
            text="Air Glove v1.0.0",
            font=("Segoe UI", 42, "bold"),   # ⬆ scaled up
            text_color="#6fdcff"
        ).pack(pady=(0, 8))

        # ---------- STATUS ----------
        self.status = ctk.CTkLabel(
            container,
            text="● Disconnected",
            text_color=RED,
            font=("Segoe UI", 15, "bold")   # ⬆ slightly bigger
        )
        self.status.pack(pady=(0, 44))

        def set_status(on):
            self.status.configure(
                text="● Connected" if on else "● Disconnected",
                text_color=GREEN if on else RED
            )

        # ---------- CONNECTION LOGIC ----------
        def connect():
            if state.running:
                return False
            try:
                state.ser = serial.Serial(
                    PORT, BAUD,
                    timeout=1,
                    dsrdtr=False,
                    rtscts=False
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
                return True
            except Exception:
                set_status(False)
                return False

        def disconnect():
            state.running = False
            if state.ser:
                state.ser.close()
                state.ser = None
            cursor_overlay.overlay.withdraw()
            restore_system_cursor()
            set_status(False)

        def toggle():
            if state.running:
                disconnect()
                btn.set_text("CONNECT")
            else:
                if connect():
                    btn.set_text("DISCONNECT")

        # ---------- BUTTONS ----------
        btn = SciFiButton(
            container,
            "CONNECT",
            toggle,
            width=300,
            height=54,
            font_size=16,
            font_size_big=18
        )
        btn.pack(pady=14)

        SciFiButton(
            container,
            "SETTINGS",
            lambda: show("settings"),
            width=300,
            height=52,
            font_size=15,
            font_size_big=17
        ).pack(pady=10)

        SciFiButton(
            container,
            "CREDITS",
            lambda: show("credits"),
            width=300,
            height=52,
            font_size=15,
            font_size_big=17
        ).pack(pady=10)

        SciFiButton(
            container,
            "EXIT",
            app.destroy,
            width=300,
            height=52,
            font_size=15,
            font_size_big=17
        ).pack(pady=10)

        # ---------- FOOTER ----------
        ctk.CTkLabel(
            self,
            text="A 3rd Year B-Tech Project",
            font=("Segoe UI", 11),
            text_color="#ffffff"
        ).place(x=16, rely=1.0, y=-16, anchor="sw")