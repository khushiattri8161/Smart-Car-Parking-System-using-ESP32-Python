# 🚗 Smart Car Parking System using ESP32 & Python

A real-time IoT-based Smart Car Parking System that detects whether a parking slot is **Available** or **Occupied** using an IR sensor connected to an ESP32. The parking status is displayed on a modern Python Tkinter GUI while LEDs provide instant visual indication.

---

## 📌 Project Overview

This project demonstrates the integration of **Embedded Systems** and **Python GUI Development**.

The ESP32 continuously reads data from an IR sensor and sends the parking status to the computer through Serial Communication. A Python application reads this data and updates a graphical dashboard in real time.

---

## ✨ Features

- 🚗 Real-time parking status detection
- 🟢 Green LED indicates parking is Available
- 🔴 Red LED indicates parking is Occupied
- 🖥️ Live Tkinter-based GUI
- 🔄 Real-time Serial Communication
- 📊 Vehicle Entry Counter
- ⚡ Fast response using ESP32

---

## 🛠️ Technologies Used

- ESP32
- Arduino IDE
- Python 3
- Tkinter
- PySerial
- IR Obstacle Sensor

---

## 🔧 Hardware Components

- ESP32 Development Board
- IR Obstacle Sensor
- Red LED
- Green LED
- 220Ω Resistors
- Breadboard
- Jumper Wires
- USB Cable

---

## 📂 Project Structure

```
Smart-Car-Parking-System/
│
├── parking.ino          # ESP32 source code
├── parking_reader.py    # Reads serial data from ESP32
├── gui.py               # Python GUI Dashboard
├── requirements.txt
├── README.md
│
├── images/
│   ├── hardware.jpg
│   ├── gui.png
│   └── circuit.png
```

---

## ⚙️ Working Principle

1. The IR sensor detects the presence of a vehicle.
2. ESP32 reads the sensor output.
3. Green LED turns ON when the parking slot is available.
4. Red LED turns ON when a vehicle occupies the slot.
5. ESP32 sends parking status (`0` = Available, `1` = Occupied) via Serial Communication.
6. Python reads the serial data using PySerial.
7. Tkinter GUI updates the parking status in real time.
8. Every

