import customtkinter as ctk
from tkinter import colorchooser

import state
from config import *
from .sci_button import SciFiButton

# ---------------- THEME ----------------
BG = "#0b0f14"
PANEL = "#0e131a"
GOLD = "#f5c26b"
OUTLINE = "#3a3f4b"
OUTLINE_HOVER = "#6b7280"
TEXT = "#cfd6e6"


# --------------------------------------------------
# Simple square arrow button
# --------------------------------------------------
class HudArrow(ctk.CTkCanvas):
    def __init__(self, parent, text, command, size=32):
        bg = parent._apply_appearance_mode(parent.cget("fg_color"))
        if bg == "transparent":
            bg = PANEL

        super().__init__(
            parent,
            width=size,
            height=size,
            bg=bg,
            highlightthickness=0
        )

        self.command = command

        self.rect = self.create_rectangle(
            1, 1, size - 1, size - 1,
            outline=OUTLINE,
            width=1.5
        )

        self.create_text(
            size // 2,
            size // 2,
            text=text,
            fill=TEXT,
            font=("Segoe UI", 12, "bold")
        )

        self.bind("<Enter>", lambda e: self.itemconfig(self.rect, outline=OUTLINE_HOVER))
        self.bind("<Leave>", lambda e: self.itemconfig(self.rect, outline=OUTLINE))
        self.bind("<Button-1>", lambda e: self.command())


# --------------------------------------------------
# Cursor icon
# --------------------------------------------------
class CursorIcon(ctk.CTkLabel):
    def __init__(self, parent, size=18):
        super().__init__(
            parent,
            text="▶",
            font=("Segoe UI", size, "bold"),
            text_color=state.CURSOR_COLOR
        )

    def set_color(self, color):
        self.configure(text_color=color)


# --------------------------------------------------
# Settings Screen
# --------------------------------------------------
class SettingsScreen(ctk.CTkFrame):
    def __init__(self, app, show):
        super().__init__(app, fg_color=BG)
        self.place(relwidth=1, relheight=1)

        self._sliders = {}

        # ---------- TITLE ----------
        ctk.CTkLabel(
            self,
            text="SETTINGS",
            font=("Segoe UI", 30, "bold"),
            text_color=GOLD
        ).pack(pady=(22, 22))

        # ---------- SCROLLABLE PANEL ----------

        panel = ctk.CTkScrollableFrame(
            self,
            fg_color=PANEL,
            corner_radius=16,
            width=560,
            height=360
        )
        panel.pack(
            padx=28,
            pady=14,
            fill="both",
            expand=True
        )

        self._slider(panel, "X SENSITIVITY", 0.1, 3.0, 0.01, DEFAULT_X,
                     lambda v: setattr(state, "X_SENS", v), "{:.2f}")

        self._slider(panel, "Y SENSITIVITY", 0.1, 3.0, 0.01, DEFAULT_Y,
                     lambda v: setattr(state, "Y_SENS", v), "{:.2f}")

        self._slider(panel, "STABILITY", 0, 50, 1, DEFAULT_STABILITY,
                     lambda v: setattr(state, "STABILITY", v), "{:.0f}")

        self._slider(panel, "SWIPE THRESHOLD", 50, 500, 1, DEFAULT_SWIPE,
                     lambda v: setattr(state, "SWIPE", v), "{:.0f}")

        self._slider(panel, "CURSOR SIZE", 0.6, 2.5, 0.1, DEFAULT_CURSOR_SCALE,
                     lambda v: setattr(state, "CURSOR_SCALE", v), "{:.2f}")

        # ---------- INVERT HORIZONTAL SWIPE ----------
        invert_h_row = ctk.CTkFrame(panel, fg_color="transparent")
        invert_h_row.pack(fill="x", padx=16, pady=(8, 12))

        ctk.CTkLabel(
            invert_h_row,
            text="INVERT H-SWIPE",
            font=("Segoe UI", 14, "bold"),
            text_color=GOLD
        ).pack(side="left")

        self.invert_h_var = ctk.BooleanVar(value=state.invert_horizontal_swipe)

        def toggle_invert():
            state.invert_horizontal_swipe = self.invert_h_var.get()

        ctk.CTkSwitch(
            invert_h_row,
            text="",
            variable=self.invert_h_var,
            command=toggle_invert,
            switch_width=42,
            switch_height=22,
            fg_color=OUTLINE,
            progress_color=GOLD,
            button_color=TEXT,
            button_hover_color=GOLD
        ).pack(side="right")

        # ---------- INVERT VERTICAL SWIPE ----------
        invert_v_row = ctk.CTkFrame(panel, fg_color="transparent")
        invert_v_row.pack(fill="x", padx=16, pady=(0, 12))

        ctk.CTkLabel(
            invert_v_row,
            text="INVERT V-SWIPE",
            font=("Segoe UI", 14, "bold"),
            text_color=GOLD
        ).pack(side="left")

        self.invert_v_var = ctk.BooleanVar(value=state.invert_vertical_swipe)

        def toggle_invert_v():
            state.invert_vertical_swipe = self.invert_v_var.get()

        ctk.CTkSwitch(
            invert_v_row,
            text="",
            variable=self.invert_v_var,
            command=toggle_invert_v,
            switch_width=42,
            switch_height=22,
            fg_color=OUTLINE,
            progress_color=GOLD,
            button_color=TEXT,
            button_hover_color=GOLD
        ).pack(side="right")

        # ---------- CHANGE CURSOR COLOR ----------
        center_wrap = ctk.CTkFrame(panel, fg_color="transparent")
        center_wrap.pack(fill="x", pady=(12, 18))

        content_row = ctk.CTkFrame(center_wrap, fg_color="transparent")
        content_row.pack(anchor="center")

        SciFiButton(
            content_row,
            "CHANGE CURSOR COLOR",
            self._pick_color,
            width=350,
            height=50,
            font_size=14,
            font_size_big=15,
            text_idle=GOLD
        ).pack(side="left", padx=(0, 14))

        self.cursor_icon = CursorIcon(content_row, size=18)
        self.cursor_icon.pack(side="left")

        # ---------- BOTTOM BAR ----------
        bottom = ctk.CTkFrame(self, fg_color="transparent")
        bottom.pack(fill="x", padx=24, pady=(8, 18))

        SciFiButton(
            bottom,
            "BACK",
            lambda: show("menu"),
            width=150,
            height=52,
            font_size=16,
            font_size_big=18
        ).pack(side="left", padx=36)

        SciFiButton(
            bottom,
            "RESTORE DEFAULTS",
            self._restore_defaults,
            width=320,
            height=52,
            font_size=16,
            font_size_big=18
        ).pack(side="right", padx=36)

        # Mouse wheel scrolling
        def _on_mousewheel(event):
            panel._parent_canvas.yview_scroll(int(-event.delta / 120) * 20, "units")

        panel.bind("<Enter>", lambda e: panel._parent_canvas.bind_all("<MouseWheel>", _on_mousewheel))
        panel.bind("<Leave>", lambda e: panel._parent_canvas.unbind_all("<MouseWheel>"))

    # --------------------------------------------------
    # Slider row
    # --------------------------------------------------
    def _slider(self, parent, label, frm, to, step, default, setter, fmt):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", padx=16, pady=5)

        ctk.CTkLabel(
            row,
            text=label,
            font=("Segoe UI", 14, "bold"),
            text_color=GOLD
        ).pack(anchor="w")

        body = ctk.CTkFrame(row, fg_color="transparent")
        body.pack(fill="x", pady=6)

        value_var = ctk.StringVar(value=fmt.format(default))

        def apply(v):
            v = round(float(v) / step) * step
            v = max(frm, min(to, v))
            value_var.set(fmt.format(v))
            setter(v)

        slider = ctk.CTkSlider(
            body,
            from_=frm,
            to=to,
            number_of_steps=int((to - frm) / step),
            width=320,
            command=apply
        )
        slider.set(default)
        slider.pack(side="left", padx=(0, 8))

        def dec():
            slider.set(slider.get() - step)
            apply(slider.get())

        def inc():
            slider.set(slider.get() + step)
            apply(slider.get())

        HudArrow(body, "<", dec).pack(side="left", padx=3)
        HudArrow(body, ">", inc).pack(side="left", padx=3)

        ctk.CTkLabel(
            body,
            textvariable=value_var,
            font=("Segoe UI", 14, "bold"),
            text_color=GOLD
        ).pack(side="left", padx=(10, 0))

        self._sliders[label] = (slider, value_var, fmt, setter)

    # --------------------------------------------------
    # Helpers
    # --------------------------------------------------
    def _pick_color(self):
        c = colorchooser.askcolor(color=state.CURSOR_COLOR)[1]
        if c:
            state.CURSOR_COLOR = c
            self.cursor_icon.set_color(c)

    def _restore_defaults(self):
        defaults = {
            "X SENSITIVITY": DEFAULT_X,
            "Y SENSITIVITY": DEFAULT_Y,
            "STABILITY": DEFAULT_STABILITY,
            "SWIPE THRESHOLD": DEFAULT_SWIPE,
            "CURSOR SIZE": DEFAULT_CURSOR_SCALE,
        }

        for label, value in defaults.items():
            slider, value_var, fmt, setter = self._sliders[label]
            slider.set(value)
            value_var.set(fmt.format(value))
            setter(value)

        state.invert_horizontal_swipe = DEFAULT_INVERT_H_SWIPE
        self.invert_h_var.set(DEFAULT_INVERT_H_SWIPE)

        state.invert_vertical_swipe = DEFAULT_INVERT_V_SWIPE
        self.invert_v_var.set(DEFAULT_INVERT_V_SWIPE)

        state.CURSOR_COLOR = DEFAULT_CURSOR_COLOR
        self.cursor_icon.set_color(DEFAULT_CURSOR_COLOR)