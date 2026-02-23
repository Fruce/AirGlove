# **AirGlove+** 🖐️🖱️

*A Gesture-Based Air Mouse System*

**AirGlove+** is a **gesture-controlled air mouse** that allows users to control the computer cursor using **hand movements**, without touching a physical mouse.
It combines an **IMU sensor (MPU6050)** with a **Python-based desktop application** to deliver real-time cursor control through intuitive motion.

This project is developed as a **3rd Year B-Tech project**, focused on human–computer interaction, hardware–software integration, and extensible gesture systems.

---

## ✨ Key Highlights

* 🎯 Real-time cursor control using hand motion
* 🖐️ MPU6050 gyroscope + accelerometer based tracking
* 🖥️ Modern Python GUI (CustomTkinter)
* 🔴 Optional on-screen cursor overlay
* 🔌 USB serial communication with microcontroller
* ⚙️ Adjustable sensitivity, smoothing, and behavior
* 📦 Windows EXE available (no Python required)
* 🧪 Designed for future ML-based gesture expansion

---

## 🧰 Tech Stack

### Hardware

* Arduino / ESP32
* MPU6050 (Gyroscope + Accelerometer)
* USB connection

### Software

* Python 3.x
* `pyserial`
* `pyautogui`
* `customtkinter`
* PyInstaller (for EXE)
* Git & GitHub

---

## 📦 Download & Run (Windows Users)

### ✅ Option 1: Run using EXE (Recommended)

1. Go to the **Releases** section (or download from repo)
2. Download `AirGlove+.exe`
3. Double-click to launch
4. Connect your device and start using AirGlove+

> 💡 No Python installation required.

---

### 🧑‍💻 Option 2: Run from Source (Developers)

#### 1️⃣ Clone the repository

```bash
git clone https://github.com/Fruce/AirGlove.git
cd AirGlove
```

#### 2️⃣ Install dependencies

```bash
pip install pyserial pyautogui customtkinter
```

#### 3️⃣ Run the application

```bash
python main.py
```

---

## 🔌 Hardware Setup

1. Connect **MPU6050** to your microcontroller via I2C
2. Upload the Arduino/ESP32 sketch from the `Arduino/` folder
3. Connect the board to your PC using USB
4. Identify the correct **COM port** in the app

---

## 🖥️ Application Features

* **Connect / Disconnect** serial device
* **Live cursor movement**
* **Settings panel** for:

  * Sensitivity
  * Stability
  * Swipe thresholds
  * Cursor overlay size & color
* **Credits & About screen**
* Clean startup with splash screen

---

## 📁 Project Structure

```
AirGlove/
│
├── main.py              # Application entry point
├── gui/                 # Modern GUI screens
│   ├── menu.py
│   ├── settings.py
│   ├── credits.py
│   └── app.py
│
├── assets/              # Icons, splash, resources
├── cursor_overlay.py    # Cursor overlay logic
├── serial_worker.py     # Serial communication
├── state.py             # Shared runtime state
├── config.py            # Tuning parameters
├── utils.py             # Helper utilities
│
├── Arduino/             # MPU6050 microcontroller code
├── README.md
└── .gitignore
```

---

## ⚙️ Configuration & Customization

You can fine-tune behavior using:

```python
config.py
```

Adjustable parameters include:

* Cursor sensitivity
* Axis inversion
* Smoothing factors
* Update frequency
* Gesture thresholds

---

## 🧠 Future Scope

* ✨ Gesture-based click & drag
* ✨ Machine-learning gesture recognition
* ✨ Wireless (Bluetooth) mode
* ✨ Cross-platform support (Linux / macOS)
* ✨ Advanced calibration UI

---

## 🧪 Project Status

🚧 **Active Development**

This project is functional but still evolving.
Expect improvements, refactors, and new features.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📜 License

This project is intended for **educational and experimental use**.
License details will be added later.

---

## 🙌 Acknowledgements

* MPU6050 open-source community
* Python open-source ecosystem
* Academic guidance & peer feedback

---

**AirGlove+** —
*Move your hand. Move your cursor. No mouse required.* ✋✨

---
