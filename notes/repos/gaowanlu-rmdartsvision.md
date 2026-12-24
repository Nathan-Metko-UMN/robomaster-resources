# RMDartsVision: onboard dart vision on Raspberry Pi Zero W, GUET, season 2021

<!-- source: https://github.com/gaowanlu/RMDartsVision -->
<!-- section: vision/dart-drone-vision -->
<!-- about: C++ and OpenCV 3 code for a Raspberry Pi Zero W inside a dart that finds the green guide light and sends its position over serial; dropped during the 2021 season. -->

C++ and OpenCV 3 program that runs inside a dart, finds the round green light above the base or outpost, and sends its bounding rectangle to embedded control over serial. By Guilin University of Electronic Technology for season 2021. Abandoned in-season because no working vision-based dart control was found.

[Repository](https://github.com/gaowanlu/RMDartsVision) · C++ · Evolution (Guilin University of Electronic Technology) · 2021 · license: MIT per README; forum post says non-commercial, credit required · last change 2022-04-22

## What you need

- Raspberry Pi Zero W
- Camera (model not stated)
- Embedded controller connected by serial (model not stated)
- Raspbian Buster
- OpenCV 3 (`libopencv-dev`)
- pthread
- g++, make, cmake

## Build and run

1. Install OpenCV on the Pi: `sudo apt-get update`, `sudo apt-get remove libopencv-dev`, `sudo apt-get autoremove`, `sudo apt-get install libopencv-dev`, `sudo ldconfig`.
2. Build from the repository root: `cmake .` then `make`. The executable goes to `bin/`.
3. Free the serial port: add `enable_uart=1` and `dtoverlay=pi3-disable-bt` to `/boot/config.txt`.
4. Stop and disable the login console with `sudo systemctl stop serial-getty@ttyAMA0.service` and `sudo systemctl disable serial-getty@ttyAMA0.service`.
5. Remove the console entry from `/boot/cmdline.txt`, then `sudo reboot`. The program uses `/dev/ttyAMA0`.
6. Start it with `sudo ./bin/Dart`.
7. Optional autostart: in `/etc/rc.local`, before `exit 0`, add `sleep 5`, `cd /SD/dart2021/bin` and `sudo ./Dart&`. Change the path to match your install.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/gaowanlu/RMDartsVision/blob/master/README.md) | Project retrospective, setup steps and file overview, in Chinese |
| [`CMakeLists.txt`](https://github.com/gaowanlu/RMDartsVision/blob/master/CMakeLists.txt) | Build configuration |
| `src/main.cpp` | Program entry point |
| `src/GreenSpot/` | Green light detection |
| `src/Serial/` | `SerialTool` handles the Linux serial port; `SerialPack` packs and unpacks protocol messages |
| `src/Camara/Camara.h` | Camera parameter settings (folder name is spelled this way) |
| `src/DartSocket/` | Sender for streaming images over TCP |
| [`client/`](https://github.com/gaowanlu/RMDartsVision/tree/master/client) | C socket receiver for the image stream |
| [`login/`](https://github.com/gaowanlu/RMDartsVision/tree/master/login) | Command-line login for the university's campus network; specific to that school |
| [`xml/`](https://github.com/gaowanlu/RMDartsVision/tree/master/xml) | XML files; contents not described |

## Good to know

- Detection is basic: threshold to a binary image, find contours, and filter by size. The author suggests also using the armor plate above the light as a feature, since that plate is the real target.
- The output is the four corners of the light's bounding rectangle in 2D image coordinates. Embedded control must turn that into steering; the README describes no flight control code.
- Serial send and receive run at the same time using threads, but there is no CRC or other message check. The author advises adding one and fixing errors.
- The author found the Pi Zero too slow. For vision in the dart body, the README suggests OpenMV or a Raspberry Pi CM4 on a custom mini carrier board.
- The author thinks vision on the dart launcher, using a mini PC and the same setup as the ground robots, is more promising, but this was not tested.
- Schedule lessons from the README: the project started late, and choosing the hardware platform and camera took a long time.
- The README gives no frame rate, detection range, hit rate, camera model, baud rate or wiring.
- The README says MIT, but no license file is in the top-level listing and GitHub states no license. Check with the author before reusing code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
