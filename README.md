# TraffixAI — Smart Junction Controller (ESP32)

A web-based traffic junction controller that uses on-device object detection
(TensorFlow.js, COCO-SSD / MobileNet) and talks to an ESP32.

## Setup for offline use
1. Run once with internet access from this folder:
   `python get_offline.py`
   This downloads the TensorFlow.js libraries and models into `libs/` and `models/`.
2. Open `index.html` in a browser.

The `libs/` and `models/` folders are not committed (see `.gitignore`).
