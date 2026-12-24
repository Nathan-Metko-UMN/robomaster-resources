# PowerOCRApp: desktop tool that reads robot power from RM2025 video (team not stated)

<!-- source: https://github.com/nssmd/OCR_robomaster -->
<!-- section: tools/other -->
<!-- about: Python desktop app that reads on-screen robot power from RM2025 video with PaddleOCR, plots power and cumulative energy, and exports CSV. -->

A Python desktop program that uses OCR to read the on-screen power number in RoboMaster 2025 video or images, sums it into energy used, plots both curves and exports CSV. It is an analysis tool, not robot code. The repository is one script plus a README.

[Repository](https://github.com/nssmd/OCR_robomaster) · Python · 2025 · license: MIT · last change 2025-01-19

## What you need

- Python 3.8 or later
- `paddleocr` (does the number reading)
- `opencv-python`
- `numpy`
- `pillow`
- `matplotlib`
- `pytesseract` (listed as required; its role is not explained)
- `tkinter`
- A video or image in which the power number is clearly visible

## Build and run

1. Install the libraries listed under needs. There is no `requirements.txt` and no versions are given.
2. Start the program. The README gives no command; `main.py` is the only script, so `python main.py` is the likely one.
3. Open an image or a video file.
4. Select the region of the frame that contains the power number.
5. If readings are wrong, adjust the HSV thresholds and the scale factor. Settings can be saved to and loaded from a JSON file.
6. Process the video and watch the live OCR result. Controls cover play/pause, jump to start or end, and skip 100 frames back or forward.
7. Plot power and cumulative energy, then export the power time series as CSV.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/nssmd/OCR_robomaster/blob/main/main.py) | The whole program; the only source file |
| [`README.md`](https://github.com/nssmd/OCR_robomaster/blob/main/README.md) | Chinese description: features, controls, red and white digit logic, default HSV thresholds |
| [`LICENSE`](https://github.com/nssmd/OCR_robomaster/blob/main/LICENSE) | MIT license text |

## Good to know

- Red and white digits are handled differently: red digits are detected with a mask but OCR runs on the original image; white digits are read from the black-and-white mask.
- Some output is not measured. An invalid red reading becomes 120 W or an interpolated value; an invalid white reading is interpolated. Check the curves against the video before relying on the energy total.
- The README gives example valid ranges of 0 to 150 W for red digits and 0 to 300 W for white digits. Readings outside the range count as invalid.
- Default red thresholds: hue 0 to 10 and 160 to 179, saturation 100 to 255, value 100 to 255. Default white thresholds: saturation up to 83, value from 151.
- The README reports no OCR accuracy, processing speed or tested video resolution, and has no sample video or screenshots.
- It was written for the RM2025 display. Another season's video may need a new region, new thresholds and different power limits.
- The repository was created on 2025-01-18 and last changed on 2025-01-19, so expect no maintenance.
- MIT license. The team is not named; the contact address is at sjtu.edu.cn.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
