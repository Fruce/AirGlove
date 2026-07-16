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
from utils import find_glove

BG = "#0b0f14"
ACCENT = "#6fdcff"
TEXT = "#b9c4d6"


class MenuScreen(ctk.CTkFrame):
    def __init__(self, app, show):
        super().__init__(app, fg_color=BG)
        self.place(relwidth=1, relheight=1)

        # ---------- THEMED POPUP ----------
        def show_no_device_popup():
            popup = ctk.CTkToplevel(self)
            popup.title("Device Not Found")
            popup.geometry("420x200")
            popup.resizable(False, False)
            popup.configure(fg_color=BG)

            popup.transient(self)
            popup.grab_set()
            popup.focus_force()

            # Center popup
            popup.update_idletasks()
            x = self.winfo_rootx() + self.winfo_width() // 2 - 270
            y = self.winfo_rooty() + self.winfo_height() // 2 - 130
            popup.geometry(f"+{x}+{y}")

            frame = ctk.CTkFrame(
                popup,
                fg_color=BG,
                border_width=1,
                border_color=ACCENT,
                corner_radius=14
            )
            frame.pack(expand=True, fill="both", padx=18, pady=18)

            ctk.CTkLabel(
                frame,
                text="Device Not Detected",
                font=("Segoe UI", 20, "bold"),
                text_color=ACCENT
            ).pack(pady=(18, 10))

            ctk.CTkLabel(
                frame,
                text="Please connect the Device to your PC first.",
                font=("Segoe UI", 14),
                text_color=TEXT,
                wraplength=360,
                justify="center"
            ).pack(pady=(0, 20))

            ctk.CTkButton(
                frame,
                text="OK",
                command=popup.destroy,
                width=140,
                height=44,
                fg_color=BG,
                text_color=ACCENT,
                hover_color="#112233",
                border_width=1,
                border_color=ACCENT,
                corner_radius=10,
                font=("Segoe UI", 14, "bold"),
            ).pack(pady=(0, 10))

        # ---------- MAIN CENTER CONTAINER ----------
        container = ctk.CTkFrame(self, fg_color=BG)
        container.pack(anchor="n", pady=80)

        # ---------- TITLE ----------
        title_container = ctk.CTkFrame(container, fg_color=BG)
        title_container.pack(fill="x")

        ctk.CTkLabel(
            title_container,
            text="AirGlove+",
            font=("Segoe UI", 58, "bold"),
            text_color=ACCENT
        ).pack(anchor="center")

        ctk.CTkLabel(
            title_container,
            text="v1.2.1",
            font=("Segoe UI", 14, "bold"),
            text_color=TEXT
        ).pack(anchor="center", padx=(240, 0), pady=(4, 0))

        # ---------- STATUS ----------
        self.status = ctk.CTkLabel(
            container,
            text="● Disconnected",
            text_color=RED,
            font=("Segoe UI", 15, "bold")
        )
        self.status.pack(pady=(50, 30))

        def set_status(on):
            self.status.configure(
                text="● Connected" if on else "● Disconnected",
                text_color=GREEN if on else RED
            )

        # ---------- CONNECTION LOGIC ----------
        def connect():
            if state.running:
                return False

            port = find_glove()

            if port is None:
                set_status(False)
                show_no_device_popup()
                return False

            try:
                state.ser = serial.Serial(
                    port,
                    BAUD,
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
                show_no_device_popup()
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
            height=65,
        )
        btn.pack(pady=10)

        SciFiButton(
            container,
            "SETTINGS",
            lambda: show("settings"),
            width=300,
            height=65,
        ).pack(pady=10)

        SciFiButton(
            container,
            "CREDITS",
            lambda: show("credits"),
            width=300,
            height=65,
        ).pack(pady=10)

        SciFiButton(
            container,
            "EXIT",
            app.destroy,
            width=300,
            height=65,
        ).pack(pady=10)

        # ---------- FOOTER ----------
        ctk.CTkLabel(
            self,
            text="A 3rd Year B-Tech Project",
            font=("Segoe UI", 11),
            text_color=TEXT
        ).place(x=16, rely=1.0, y=-1, anchor="sw")