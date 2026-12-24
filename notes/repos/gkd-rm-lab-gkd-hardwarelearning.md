# GKD_HardwareLearning: STM32, PCB and embedded study path for new members, GKD team

<!-- source: https://github.com/GKD-RM-Lab/GKD_HardwareLearning -->
<!-- section: learning/electrical-courses -->
<!-- about: Seven-stage study outline from GKD for new hardware and embedded members: STM32, PCB design, soldering, PID, then advanced branches; no code or board files. -->

A single-page, seven-stage study outline for new hardware and embedded control members, by GKD (University of Chinese Academy of Sciences). It goes from first STM32 programs to PCB design, PID and advanced options. It is a reading guide, with no code, schematics or board files, and is not tied to one robot.

[Repository](https://github.com/GKD-RM-Lab/GKD_HardwareLearning) · GKD (University of Chinese Academy of Sciences) · license: not stated · last change 2025-04-20

## What you need

- STM32 development board; the first PCB project assumes an STM32F103C8T6 minimum system board
- Simple sensor and communication modules, such as a temperature and humidity sensor (written as DH11) and a matrix keypad
- JLCEDA Pro (EasyEDA Pro) for schematics and PCB layout
- Soldering station, tips, heat-resistant mat or sponge, solder wire, flux, tweezers
- Multimeter and DC power supply
- C for the early stages, C++ for the advanced stages
- Optional Linux board for the later branch: Orange Pi, Raspberry Pi, Jetson Nano or NX

## Build and run

1. Before starting, learn the RoboMaster match format, basic rules and main robot parts such as chassis, gimbal, suspension and friction wheels.
2. Stage 1: watch the three linked Bilibili videos, on toolchain setup and programming basics, microcontroller basics, and schematic and PCB design.
3. Stage 2: do small projects on a development board: read temperature and humidity, run matrix multiply and inverse with the STM32 DSP library, and handle matrix keypad input.
4. Stage 3: learn JLCEDA Pro, component and PCB terms, and soldering of 0603 resistors and capacitors and small-package chips.
5. Stage 3 project: design and solder your own STM32F103C8T6 minimum system board, then run your earlier programs on it.
6. Stage 4: learn PID tuning and cascade control (inner and outer loops), implement them in C, and use a PC waveform viewer to help tuning.
7. Stage 5: choose a branch: digital power, FPGA, embedded Linux, or motion control and signal processing (filters, IMU and magnetometer fusion).
8. Stage 6: study control theory (LQR, MPC) and robot models such as wheel-legged robots, quadrupeds and multirotors, then deploy algorithms in C++ on Linux-class hardware.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GKD-RM-Lab/GKD_HardwareLearning/blob/master/README.md) | The whole guide: seven stages, three video links and a link to the team's supercapacitor repository |
| [`image.png`](https://github.com/GKD-RM-Lab/GKD_HardwareLearning/blob/master/image.png) | The only image file in the repository; its content was not checked |

## Good to know

- The three tutorial videos are on Bilibili, and the README does not say whether they have English subtitles. A team that does not read Chinese can keep the stage order and substitute English STM32 and PCB courses.
- Only stage 1 links to lessons. For the practice projects and the STM32F103C8T6 board, readers are told to search online, and no reference design is given.
- The guide gives no time estimates, exercises with solutions, or criteria for finishing a stage.
- Branch advice: digital power needs strong analog knowledge and careful PCB layout; FPGA needs digital logic and hard programming but little board design; embedded Linux needs no board design.
- Supercapacitors are treated as a separate hardware module. The README only points to the team's other repository, `GKD-RM-Lab/SuperCap_GKD`.
- The README says the team planned to update the tutorials over the winter break. The last recorded change is 2025-04-20, and the README still links to the original external videos.
- No license is stated, so ask the team before republishing or adapting the text.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
