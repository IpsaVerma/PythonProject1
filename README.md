# 🖐️ Hand Gesture Volume Control using OpenCV & Machine Learning

### 📖 Overview

This project allows users to control their system’s audio volume using **hand gestures** detected via webcam. It uses **OpenCV** and **Mediapipe** for real-time hand tracking and **PyCaw** to control system volume. The distance between the thumb and index finger is mapped to the volume level, making it a touch-free and intuitive control method.

------------------------------------

### 🧠 Technologies Used

* **Python**
* **OpenCV (cv2)** — Real-time video capture and processing
* **Mediapipe** — Hand landmark detection and tracking
* **NumPy** — Mathematical operations
* **PyCaw** — System volume control on Windows
* **Math Library** — Distance calculation

------------------------------------

### ⚙️ How It Works

1. Webcam captures live video feed.
2. Mediapipe detects hand landmarks.
3. The distance between thumb and index finger is measured.
4. The distance is converted into a volume percentage.
5. Volume adjusts dynamically in real-time.

------------------------------------

### 🚀 How to Run

1. Clone this repository

   ```bash
   git clone https://github.com/yourusername/hand-gesture-volume-control.git
   cd hand-gesture-volume-control

2. Install dependencies

   ```bash
   pip install opencv-python mediapipe numpy pycaw comtypes
   ```
3. Run the program

   ```bash
   python main.py
   ```

------------------------------------

### 🎯 Output

* Fingers close ➜ Volume Low 🔈
* Fingers apart ➜ Volume High 🔊

------------------------------------

### 💡 Future Scope

* Add brightness and mute control.
* Use custom gestures for specific actions.
* Integrate with IoT or media devices.

------------------------------------

**Ipsa**
B.Tech CSE | AI-ML Enthusiast
