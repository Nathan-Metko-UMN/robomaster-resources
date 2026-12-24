# RM3Vision algorithm report: armor plate auto-aim and nine-cell power rune detection

<!-- source: https://github.com/RonghaoXXXu/RM3Vision -->
<!-- section: vision/auto-aim -->
<!-- about: Design notes for an older OpenCV auto-aim program covering armor plate detection, angle solving, the serial protocol, tuning values and known limits. -->

Design document for RM3Vision, a classical OpenCV vision program for infantry robots; the team is not stated. The file is dated 2020-09-09, but it targets the old nine-cell power rune, which later seasons replaced, so treat the rune part as history. The armor plate part is still readable as a baseline.

[Chinese PDF](https://raw.githubusercontent.com/RonghaoXXXu/RM3Vision/master/%E7%AE%97%E6%B3%95%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Repo](https://github.com/RonghaoXXXu/RM3Vision) · 11 pages

## Key points

- Camera is a KS2A17 module. The rune mode uses 640x480 YUV at 30 fps for its taller view and better image. Auto-aim uses 640x480 MJPG at 120 fps up close and 1280x720 MJPG at 60 fps at long range.
- OpenCV 3.0.0 VideoCapture on Ubuntu 14.04 could not select frame rate and resolution, so the authors wrote their own V4L2 capture class that still outputs OpenCV Mat images.
- Range mode follows the PnP distance, with two thresholds to stop rapid switching: far to near at 2.0 m, near to far at 2.8 m. The search window must be rescaled and shifted when the resolution changes.
- Armor plate search stays near the last hit and grows each frame after a loss; the old result is dropped after 60 missed frames. Light bars are found by comparing brightness inside the bar with the area beside it.
- Light bar pairs are scored on angle difference, tilt and how level the line between them is. False hits are cut by a width change limit of 50% between frames, a height check against the gimbal, color, gradient and a template match.
- The rune detector finds nine rectangles, flattens the view and picks the odd cell using ORB matching or edge counts. It only outputs a cell when recent results agree. The goal was under 1.5 s per target, including the shot.
- Aim angles come from PnP with known target sizes, then a camera-to-gimbal transform. The solver corrects for the barrel's offset from the gimbal axis and for gravity drop; the simple version ignores air drag.
- The serial link sends an 8-byte frame: 0xFF header, yaw x 100, pitch x 100, a 16-bit mode or target field, and 0xFE tail. The reply frame is 4 bytes with two command bytes.
- Reported full-image processing time with NEON instructions is 8 ms at 640x480 and 20 ms at 1280x720. It is much lower once a target is found, because only a small area is searched.
- Admitted limits: the rolling shutter camera distorts moving targets and causes some misses, so they suggest a high-rate global shutter camera.
- Prediction is a quadratic fit over the last 5 valid results. The authors say it works poorly when gimbal and target both move, and suggest adding gimbal yaw and pitch data. They blame feeding and flight time for most of the delay.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Requirements, source file list and system diagram |
| 3 | Camera modes and why each is used |
| 4 | Power rune detection steps and voting |
| 5-6 | Armor plate detection, parameters and range switching |
| 6-8 | Angle solving, barrel offset, gravity and solver interface |
| 8 | Motion prediction |
| 8-9 | Serial protocol |
| 9-10 | Configuration file with sample values |
| 11 | Debug options, timing results, limits and future work |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
