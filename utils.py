# utils.py
import os
import sys

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

from serial.tools import list_ports

def find_glove():
    for port in list_ports.comports():
        if "ch9102" in port.description.lower():
            print(f"Found glove on {port.device}")
            
            return port.device
    print("Glove not found")
    return None