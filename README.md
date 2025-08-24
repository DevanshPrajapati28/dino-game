# 🖐️ Dino Game Automation with Hand Gestures

A Python-based automation bot that plays the Chrome Dinosaur Game using real-time hand gesture recognition. Built with MediaPipe for gesture tracking and PyAutoGUI for simulating keypresses, this project lets you control the Dino with a simple hand movement—no keyboard needed!

## 📸 Demo

Raise your hand to make the Dino jump!  
Gesture-based control makes gameplay hands-free and fun.

## 🧰 Tech Stack

- **Python**
- **MediaPipe** – for hand tracking and gesture recognition
- **PyAutoGUI** – to simulate keyboard input
- **OpenCV** – for video capture and visualization

## 🚀 How It Works

1. Captures video from your webcam.
2. Uses MediaPipe to detect hand landmarks.
3. Monitors the position of your index finger or palm.
4. When a jump gesture is detected (e.g., raised hand), it triggers a spacebar press using PyAutoGUI.

## 📦 Installation

```bash
git clone https://github.com/DevanshPrajapati28/dino-game.git
cd dino-game
python dino.py

