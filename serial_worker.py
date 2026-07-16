import time
import threading
import pyautogui
import serial
import state
from config import *

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0


def serial_loop():
    while state.running:
        try:
            line = state.ser.readline().decode(errors="ignore").strip()
        except:
            break

        if "," not in line:
            continue

        try:
            yaw_rate, pitch_rate = map(float, line.split(","))
        except:
            continue

        now = time.time()

        # ---------- SWIPE DETECTION ----------
        if abs(yaw_rate) > state.SWIPE and now - state.last_horizontal_swipe > SWIPE_COOLDOWN:
            state.last_horizontal_swipe = now
            state.freeze_mouse_until = now + FREEZE_TIME

            # Base direction (FIXED)
            swipe_right = yaw_rate > 0

            # Invert only when enabled
            if state.invert_horizontal_swipe:
                swipe_right = not swipe_right

            pyautogui.press("left" if swipe_right else "right")
            continue

        # ---------- UP / DOWN SWIPE ----------
        if abs(pitch_rate) > state.SWIPE and now - state.last_vertical_swipe > SWIPE_COOLDOWN:
            state.last_vertical_swipe = now
            state.freeze_mouse_until = now + FREEZE_TIME

            # Base direction
            swipe_up = pitch_rate > 0

            # Invert only when enabled
            if state.invert_vertical_swipe:
                swipe_up = not swipe_up

            pyautogui.press("up" if swipe_up else "down")
            continue

        # ---------- STABILITY FILTER ----------
        if abs(yaw_rate) < state.STABILITY:
            yaw_rate = 0
        if abs(pitch_rate) < state.STABILITY:
            pitch_rate = 0

        # ---------- FREEZE AFTER SWIPE ----------
        if now < state.freeze_mouse_until:
            continue

        # ---------- CURSOR MOVEMENT ----------
        pyautogui.moveRel(
            yaw_rate * state.X_SENS,
            pitch_rate * state.Y_SENS
        )


def start_serial():
    state.running = True
    threading.Thread(target=serial_loop, daemon=True).start()