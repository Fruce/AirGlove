# main.py
import ctypes

ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
    "airglove.app.v1"
)
from gui.app import start_app

if __name__ == "__main__":
    start_app()