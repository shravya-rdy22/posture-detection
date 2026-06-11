# AI-Based Real-Time Posture Detection System

## Overview

The AI-Based Real-Time Posture Detection System is a computer vision application that monitors a user's sitting posture through a webcam and provides instant visual feedback. The system uses MediaPipe Pose Estimation and OpenCV to detect body landmarks and classify posture as correct or incorrect in real time.

This project helps users maintain healthy sitting habits by identifying poor posture and displaying corrective alerts.

---

## Features

✅ Real-time webcam posture monitoring

✅ Human pose landmark detection using MediaPipe

✅ Visual skeleton tracking

✅ Green indicator for correct posture

✅ Red warning for incorrect posture

✅ Real-time posture feedback messages

✅ Good posture percentage tracking

✅ Lightweight and easy to run

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

---

## How It Works

1. Captures live video from the webcam.
2. Detects body landmarks using MediaPipe Pose.
3. Tracks the alignment between the ear and shoulder.
4. Determines whether the posture is correct or incorrect.
5. Displays:
   - "GOOD POSTURE" (Green)
   - "FIX YOUR POSTURE" (Red)
6. Calculates and displays the percentage of good posture maintained during the session.

---

## Project Structure

```text
AI-Posture-Detection-System/
│
├── posture.py
├── requirements.txt
├── README.md
└── screenshots/
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Posture-Detection-System.git
cd AI-Posture-Detection-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python posture.py
```

---

## Output

### Correct Posture

- Green skeleton visualization
- "GOOD POSTURE" message displayed
- Posture score increases

### Incorrect Posture

- Red skeleton visualization
- "FIX YOUR POSTURE" warning displayed
- Posture score remains unchanged

---

## Future Improvements

- Audio alerts for incorrect posture
- Posture history tracking
- Daily posture analytics dashboard
- Desktop notifications
- Multiple posture classification levels
- Web-based monitoring dashboard

---

## Learning Outcomes

Through this project, I gained experience in:

- Computer Vision
- Real-Time Video Processing
- Pose Estimation
- OpenCV
- MediaPipe
- Python Development
- Human-Computer Interaction

---

## Author

**Vaishnavi Gaddam**

Computer Science Engineering Student

Interested in:
- Artificial Intelligence
- Machine Learning
- Computer Vision
- Full Stack Development

---

## License

This project is created for educational and learning purposes.
