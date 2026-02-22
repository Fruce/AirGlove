# ui_sci_button.py
import customtkinter as ctk


class SciFiButton(ctk.CTkCanvas):
    def __init__(self, 
                 parent, 
                 text, 
                 command, 
                 width=280, 
                 height=56, 
                 font_size=18, 
                 font_size_big=20,
                 text_idle=None):
        # Resolve background color safely (Canvas cannot use "transparent")
        parent_bg = parent.cget("fg_color")
        if parent_bg == "transparent":
            parent_bg = "#0b0f14"

        super().__init__(
            parent,
            width=width,
            height=height,
            bg=parent_bg,
            highlightthickness=0
        )
        
        self.font_size = font_size
        self.font_size_big = font_size_big
        
        self.command = command
        self.text = text
        self.w = width
        self.h = height

        self.base = "#0e131a"
        self.edge_idle = "#2a2f3a"
        self.edge_hover = "#f5a623"
        self.text_idle = text_idle if text_idle else "#cfd6e6"
        self.text_hover = "#ffcc66"

        self.draw(normal=True)
        self.bind_events()

    # -------------------------------------------------
    # DRAW
    # -------------------------------------------------
    def draw(self, normal=True):
        self.delete("all")

        edge = self.edge_idle if normal else self.edge_hover
        text_color = self.text_idle if normal else self.text_hover
        font_size = self.font_size if normal else self.font_size_big

        # Main angled panel
        self.create_polygon(
            14, 0,
            self.w - 6, 0,
            self.w, self.h // 2,
            self.w - 6, self.h,
            14, self.h,
            0, self.h // 2,
            fill=self.base,
            outline=edge,
            width=2
        )

        # Accent lines
        self.create_line(20, 4, 60, 4, fill=edge, width=2)
        self.create_line(
            self.w - 60,
            self.h - 4,
            self.w - 20,
            self.h - 4,
            fill=edge,
            width=2
        )

        # Button text
        self.create_text(
            self.w // 2,
            self.h // 2,
            text=self.text,
            fill=text_color,
            font=("Segoe UI", font_size, "bold")
        )

    # -------------------------------------------------
    # EVENTS
    # -------------------------------------------------
    def bind_events(self):
        self.bind("<Enter>", self._on_hover)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", lambda e: self.command())

    def _on_hover(self, _):
        self.draw(normal=False)

    def _on_leave(self, _):
        self.draw(normal=True)

    # -------------------------------------------------
    # PUBLIC API
    # -------------------------------------------------
    def set_text(self, new_text):
        """Update button text dynamically (CONNECT ↔ DISCONNECT)."""
        self.text = new_text
        self.draw(normal=True)