# Hand Tracking with AR HUD using MediaPipe and OpenCV 🖐️✨

Track hands in real-time using your webcam and visualize interactive AR overlays with Python and MediaPipe. Perfect for learning computer vision, gesture recognition, and AR interface basics in a simple way!

---

## 📋 Table of Contents
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Troubleshooting](#-troubleshooting)
- [Resources & Credits](#-resources--credits)

---

## 🚀 Features
* **Real-time Tracking:** High-performance hand detection using Google's MediaPipe.
* **AR HUD:** Draws custom "Head-Up Display" elements (circles/text) anchored to specific palm landmarks.
* **Auto-Recording:** Automatically records your webcam feed and saves it as `ar_recording.avi`.

---

## 🛠️ Prerequisites
Before you begin, ensure you have the following:
* **Operating System:** Windows, macOS, or Linux.
* **Python:** Version 3.7 or higher installed.
* **Hardware:** A webcam (built-in or USB).
* **Libraries:** `opencv-python`, `mediapipe`, `numpy`.

---

## ⚙️ Installation & Setup

Follow these steps to set up your development environment completely from scratch.

### 1. Clone or Download
Clone this repository or download the code to a folder on your machine.

### 2. Create a Virtual Environment
It is best practice to use a virtual environment to keep your dependencies organized. Open your terminal/command prompt inside the project folder and run:

```bash
python -m venv ar_hand_env
```
### 3. Activate the Environment
On Windows:

```
ar_hand_env\Scripts\activate
```
On macOS/Linux:
```
source ar_hand_env/bin/activate
```
### 4. Install Dependencies

```
pip install --upgrade pip
pip install opencv-python mediapipe numpy
```
### 🎬 Usage
Ensure your webcam is connected.

Navigate to your project folder in the terminal (make sure your environment is activated).

### Run the main script:

Bash
```
python ar_hand_tracking.py
```
### Controls:

* A window will launch showing the webcam feed with the AR overlays.

* Press Esc to quit the application.

* Check your project folder for ar_recording.avi to see the recorded video!