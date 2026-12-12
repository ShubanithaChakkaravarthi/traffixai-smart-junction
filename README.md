# TraffixAI: Smart Junction Controller

A smart traffic junction controller with browser-based object detection, designed to work with an ESP32. The web app detects vehicles and people through the camera, and the controller is built to manage junction signals based on what it sees.

## Features

- Real-time object detection in the browser using TensorFlow.js (COCO-SSD and MobileNet models)
- Web dashboard for monitoring the junction
- ESP32 integration for controlling junction hardware
- Offline mode: download all libraries and models once, then run without internet

## Technologies

- JavaScript, HTML, CSS
- TensorFlow.js (tfjs 4.17.0, coco-ssd 2.2.3)
- MobileNet v2
- ESP32
- Python (offline setup script)

## Project Structure

## Getting Started

### Option 1: Run with internet

Open `index.html` in a modern browser such as Chrome or Edge.

### Option 2: Run offline

1. Install Python 3.
2. From this folder, with internet access, run:
   ```bash
   python get_offline.py
   ```
   This downloads the TensorFlow.js libraries and models into `libs/` and `models/`.
3. Open `index.html` in your browser. It now works without internet.

## Notes

- Allow camera access when the browser asks, since detection needs the webcam.
- The `libs/` and `models/` folders are excluded from Git because they are large. Run `get_offline.py` on each new computer.

## Author

**Shubanitha Chakkaravarthi**: Electronics and Communication Engineering student
[GitHub](https://github.com/ShubanithaChakkaravarthi) · [LinkedIn](https://linkedin.com/in/shubanitha-chakkaravarthi-46540b338)
