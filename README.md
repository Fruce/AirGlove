# AirGlove 🖐️🖱️

AirGlove is a **gesture-based air mouse** that lets you control your computer cursor using **hand movements** instead of a physical mouse. It combines an **IMU sensor (MPU6050)** with **Python-based cursor control and GUI**, enabling smooth, real-time interaction.

This project is experimental, hardware-driven, and focused on learning, customization, and extensibility.

---

## ✨ Features

* 🎯 Real-time cursor movement using hand motion
* 🖐️ Gyroscope + accelerometer based control (MPU6050)
* 🖥️ Python GUI for connection & settings
* 🔴 Optional cursor overlay / visual indicator
* 🔌 Serial communication with microcontroller
* ⚙️ Configurable sensitivity and behavior
* 🧪 Designed for experimentation and future ML gestures

---

## 🛠️ Tech Stack

### Hardware

* Microcontroller (Arduino / ESP32)
* MPU6050 (Gyroscope + Accelerometer)
* USB connection

### Software

* Python 3.x
* `pyserial`
* `pyautogui`
* `tkinter`
* Git & GitHub

---

## 📁 Project Structure

```
AirGlove/
│
├── __init__.py
├── main.py            # Application entry point
├── gui.py             # GUI interface
├── cursor_overlay.py  # Cursor indicator / overlay
├── serial_worker.py   # Serial communication logic
├── state.py           # Shared application state
├── config.py          # Configuration & tuning values
│
├── arduino/            # (optional) Microcontroller code
│   └── mpu6050.ino
│
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AirGlove.git
cd AirGlove
```

### 2️⃣ Install dependencies

```bash
pip install pyserial pyautogui
```

(`tkinter` comes preinstalled with most Python distributions)

---

## 🔌 Hardware Setup

1. Connect the **MPU6050** to your microcontroller (I2C)
2. Flash the provided Arduino/ESP32 sketch
3. Connect the board to your PC via USB
4. Note the **COM port**

---

## ▶️ Running the Project

```bash
python main.py
```

* Open the GUI
* Connect to the correct serial port
* Move your hand → cursor moves

⚠️ Disable `pyautogui.FAILSAFE` only if you know what you’re doing.

---

## ⚙️ Configuration

Tuning options can be found in:

```python
config.py
```

You can adjust:

* Cursor sensitivity
* Axis inversion
* Smoothing factors
* Update rates

---

## 🧠 Future Plans

* ✨ Gesture-based clicks
* ✨ Machine-learning gesture recognition
* ✨ Wireless (Bluetooth) mode
* ✨ Cross-platform support
* ✨ Better calibration UI

---

## 🧪 Status

🚧 **Work in progress**

This project is actively evolving. Expect breaking changes.

---

## 🤝 Contributing

Pull requests are welcome.

1. Fork the repo
2. Create a feature branch
3. Commit changes
4. Open a PR

---

## 📜 License

This project is for educational and experimental use.
License to be added.

---

## 🙌 Acknowledgements

* MPU6050 community resources
* Python open-source ecosystem

---

**AirGlove** — control your computer, literally in the air ✋✨
