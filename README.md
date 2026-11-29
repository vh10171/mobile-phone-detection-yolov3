
# Mobile Phone Detection System for Online Learning

## Project Overview
A real-time computer vision project that detects mobile phones using a webcam, Python, OpenCV and the YOLOv3 object detection model.

The system draws a bounding box around a detected mobile phone and displays a warning. If the phone remains detected for 30 seconds, an audio alert is triggered.

## Technologies Used
- Python
- OpenCV
- YOLOv3
- COCO Dataset
- Computer Vision

## Features
- Real-time webcam detection
- Mobile phone detection using YOLOv3
- Red bounding box around detected phones
- On-screen detection warning
- Audio alert after 30 seconds of continuous detection

## How It Works
1. Captures video from the webcam.
2. Processes each frame using YOLOv3.
3. Checks whether the detected object belongs to the "cell phone" class.
4. Draws a bounding box when a phone is detected.
5. Tracks the detection duration and triggers an alert after 30 seconds.

## Testing
I tested the detector with:
- Samsung mobile phone
- Apple iPhone
- Air conditioner remote
- Charger pin
- Small toy

In my initial tests, both phones were detected, while the other tested objects were not identified as mobile phones.

These are preliminary tests, not a formal accuracy evaluation.

## Requirements
- Python
- OpenCV
- NumPy
- Webcam
- YOLOv3 configuration, weights and COCO class-name files

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the YOLOv3 model files and place them in the project folder:
- yolov3.weights
- yolov3.cfg
- coco.names

The weights file is not included in this repository because of its large size.

## Run the Project

```bash
python main.py
```

Press `q` to close the webcam window.

## Future Improvements
- Improve detection stability
- Prevent repeated audio alerts
- Evaluate precision and recall on a larger test dataset
- Add support for additional notification methods
- Explore integration with online learning platforms

## Limitations
- Requires a webcam.
- Currently designed for Windows because it uses the winsound module.
- Detection performance depends on lighting, camera quality, phone visibility and model confidence.
- It is a detection prototype, not a complete online-class monitoring platform.
