# EyePause 👁️⏸️

A real-time computer vision application that automatically pauses and resumes video playback based on the user's eye state.

EyePause uses MediaPipe Face Mesh and OpenCV to detect facial landmarks, extract eye landmarks, calculate the Eye Aspect Ratio (EAR), and determine whether the user's eyes are open or closed. When the eyes remain closed for a configurable duration, the system automatically pauses video playback and resumes when the eyes reopen.

---

## Demo

![EyePause Demo](assets/eyepause-demo.gif)

---

## Screenshots

### Open State

![Open State](assets/open-state.png)

### Paused State

![Paused State](assets/paused-state.png)

---

## Features

* Real-time webcam processing
* Face detection using MediaPipe Face Mesh
* Eye landmark extraction
* Eye Aspect Ratio (EAR) calculation
* Eye closure detection
* Pause state management
* Automatic video playback control
* Event logging
* Modular architecture

---

## Project Architecture

```text
Camera
   ↓
Face Mesh Detection
   ↓
Eye Landmark Extraction
   ↓
EAR Calculation
   ↓
Eye State Detection
   ↓
Pause State Manager
   ↓
Playback Controller
   ↓
Video Pause / Resume
```

---

## Folder Structure

```text
EyePause/
│
├── assets/
│   ├── eyepause-demo.gif
│   ├── open-state.png
│   └── paused-state.png
│
├── vision/
│   ├── camera.py
│   ├── face_mesh_detector.py
│   └── eye_extractor.py
│
├── logic/
│   ├── eye_openness.py
│   └── pause_state.py
│
├── output/
│   ├── display.py
│   ├── logger.py
│   └── playback_controller.py
│
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* PyAutoGUI

---

## Installation

Clone the repository:

```bash
git clone https://github.com/copymunjid-dotcom/EyePause.git
cd EyePause
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

---

## How It Works

1. Captures live frames from the webcam.
2. Detects facial landmarks using MediaPipe Face Mesh.
3. Extracts eye landmarks from the detected face.
4. Calculates Eye Aspect Ratio (EAR).
5. Determines whether eyes are open or closed.
6. Tracks eye closure duration.
7. Automatically pauses or resumes video playback.

---

## Future Improvements

* Mobile application support
* VLC API integration
* Custom-trained eye-state classifier
* Blink analytics dashboard
* Multi-user support
* Eye fatigue monitoring

---

## Author

**Munjid**

Computer Science Student | AI & Computer Vision Enthusiast
