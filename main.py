# main.py

import tkinter as tk
from gui import start_gui
from cursor_overlay import init_overlay

root = tk.Tk()
init_overlay(root)
start_gui(root)