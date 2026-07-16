# gui/credits.py
import customtkinter as ctk
from .sci_button import SciFiButton


class CreditsScreen(ctk.CTkFrame):
    def __init__(self, app, show):
        super().__init__(app, fg_color="#0b0f14")
        self.place(relwidth=1, relheight=1)

        # ================== MAIN COLUMN ==================
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(anchor="n")

        # =================================================
        # 1) CREDITS + AIRGLOVE BLOCK
        # =================================================
        top_block = ctk.CTkFrame(main, fg_color="transparent")
        top_block.pack()

        ctk.CTkLabel(
            top_block,
            text="CREDITS",
            font=("Segoe UI", 32, "bold"),
            text_color="#f5c26b"
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            top_block,
            text="AirGlove\nGesture-based Air Mouse",
            font=("Segoe UI", 16),
            justify="center",
            text_color="#e6ebf2"
        ).pack()

        # ================== SPACER ==================
        ctk.CTkFrame(main, fg_color="transparent", height=55).pack()

        # =================================================
        # 2) TEAM MEMBERS BLOCK
        # =================================================
        team_block = ctk.CTkFrame(main, fg_color="transparent")
        team_block.pack(fill="x")

        ctk.CTkLabel(
            team_block,
            text="Team Members:",
            font=("Segoe UI", 17, "bold"),
            text_color="#6fdcff",
            anchor="w"
        ).pack(anchor="w", padx=30, pady=(0, 12))

        team_table = ctk.CTkFrame(team_block, fg_color="transparent")
        team_table.pack(fill="x", padx=30)

        team_table.grid_columnconfigure(0, minsize=190)
        team_table.grid_columnconfigure(1, weight=1)

        team = [
            ("1. Aamrit Sen", "Chief Engineer & Coder"),
            ("2. Arnab Kar", "Research & Documentation"),
            ("3. Debajyoti Mohanta", "Team Leader & Project Coordinator"),
            ("4. Tirthankar Dey", "Designer"),
        ]

        for r, (name, role) in enumerate(team):
            ctk.CTkLabel(
                team_table,
                text=name,
                font=("Segoe UI", 16, "bold"),
                text_color="#ffbf5e",
                anchor="w"
            ).grid(row=r, column=0, sticky="w", pady=6)

            ctk.CTkLabel(
                team_table,
                text=f"({role})",
                font=("Segoe UI", 15),
                text_color="#b9c4d6",
                anchor="w",
                wraplength=420
            ).grid(
                row=r, column=1,
                sticky="w",
                padx=(30, 0),
                pady=6
            )

        # ================== SPACER ==================
        ctk.CTkFrame(main, fg_color="transparent", height=35).pack()

        # =================================================
        # 3) TECH STACK + BACK BUTTON
        # =================================================
        bottom_block = ctk.CTkFrame(main, fg_color="transparent")
        bottom_block.pack()

        ctk.CTkLabel(
            bottom_block,
            text="MPU6050 • Python • CustomTkinter",
            font=("Segoe UI", 14),
            text_color="#e6ebf2"
        ).pack(pady=(0, 20))

        SciFiButton(
            bottom_block,
            "BACK",
            lambda: show("menu"),
            width=180,
            height=52,
            font_size=18,
            font_size_big=20
        ).pack()