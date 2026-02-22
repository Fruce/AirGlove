# gui/credits.py
import customtkinter as ctk


class CreditsScreen(ctk.CTkFrame):
    def __init__(self, app, show):
        super().__init__(app, fg_color="#0b0f14")
        self.place(relwidth=1, relheight=1)

        ctk.CTkLabel(
            self,
            text="CREDITS",
            font=("Segoe UI", 26, "bold"),
            text_color="#6fdcff"
        ).pack(pady=30)

        ctk.CTkLabel(
            self,
            text=(
                "AirGlove\n\n"
                "Gesture-based Air Mouse\n\n"
                "Developed by Fruce\n\n"
                "MPU6050 • Python • CustomTkinter"
            ),
            font=("Segoe UI", 16),
            justify="center",
            text_color="#e6ebf2"
        ).pack(pady=10)

        ctk.CTkButton(self, text="BACK", command=lambda: show("menu")).pack(pady=30)