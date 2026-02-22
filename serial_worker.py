# serial_worker.py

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
            line = state.ser.readline().decode(errors='ignore').strip()
        except:
            break

        if ',' not in line:
            continue

        try:
            yaw_rate, pitch_rate = map(float, line.split(','))
        except:
            continue

        now = time.time()

        if abs(yaw_rate) > state.SWIPE and now - state.last_swipe_time > SWIPE_COOLDOWN:
            state.last_swipe_time = now
            state.freeze_mouse_until = now + FREEZE_TIME
            pyautogui.press('left' if yaw_rate > 0 else 'right')
            continue

        if abs(yaw_rate) < state.STABILITY:
            yaw_rate = 0
        if abs(pitch_rate) < state.STABILITY:
            pitch_rate = 0

        if now < state.freeze_mouse_until:
            continue

        pyautogui.moveRel(yaw_rate * state.X_SENS, pitch_rate * state.Y_SENS)

def start_serial():
    state.running = True
    threading.Thread(target=serial_loop, daemon=True).start()