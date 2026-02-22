# gui/widgets.py
import customtkinter as ctk


def hud_slider(parent, label, frm, to, step, initial, setter):
    block = ctk.CTkFrame(parent, fg_color="transparent")
    block.pack(fill="x", pady=10)

    ctk.CTkLabel(
        block,
        text=label,
        font=("Segoe UI", 14, "bold"),
        text_color="#e6ebf2"
    ).pack(anchor="w", padx=6)

    row = ctk.CTkFrame(block, fg_color="transparent")
    row.pack(fill="x", pady=4)

    value_var = ctk.StringVar(value=f"{initial:.2f}" if step < 1 else f"{int(initial)}")

    def apply(val):
        val = round(float(val) / step) * step
        slider.set(val)
        value_var.set(f"{val:.2f}" if step < 1 else f"{int(val)}")
        setter(val)

    ctk.CTkButton(row, text="<", width=36, command=lambda: apply(slider.get() - step)).pack(side="left")

    slider = ctk.CTkSlider(
        row,
        from_=frm,
        to=to,
        number_of_steps=int((to - frm) / step),
        command=apply
    )
    slider.set(initial)
    slider.pack(side="left", fill="x", expand=True, padx=6)

    ctk.CTkButton(row, text=">", width=36, command=lambda: apply(slider.get() + step)).pack(side="left")

    ctk.CTkLabel(
        row,
        textvariable=value_var,
        width=60,
        font=("Segoe UI", 13, "bold"),
        text_color="#6fdcff"
    ).pack(side="right", padx=6)

    return slider