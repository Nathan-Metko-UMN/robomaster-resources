# RoboMentors_Board: beginner STM32F427 exercises for the RoboMaster Type A board

<!-- source: https://github.com/sikaxn/RoboMentors_Board -->
<!-- section: embedded/tutorials -->
<!-- about: Keil 5 project with about 20 beginner exercises for the RoboMaster Type A board (STM32F427), from LEDs and CAN to a remote-controlled chassis with PID. -->

A Keil 5 project with about 20 short exercises, from LEDs to a remote-controlled chassis with PID. It is teaching code reorganized from DJI's Type A board examples, not firmware for a competition robot. Gimbal control by remote is listed as not done.

[Repository](https://github.com/sikaxn/RoboMentors_Board) · C · license: not stated · last change 2019-12-14

## What you need

- RoboMaster Type A development board, or the RoboMentors board (STM32F427IIH6, onboard IMU)
- 4 M3508 geared motors with 4 C620 ESCs for the chassis exercises
- 2 GM6020 gimbal motors (on the shopping list, but the gimbal exercise is not done)
- RoboMaster remote controller
- RoboMaster center board
- TB47D battery and battery mount
- Servo, photoelectric sensor and Hall/magnetic sensor for those exercises
- Keil 5 on a PC

## Build and run

1. Open `Project/RoboMentors_Board.uvprojx` in Keil 5.
2. In the project tree on the left, open `RoboMentors_Board -> app -> study_task.c`.
3. All finished exercises are in that file, commented out. Uncomment the one you want to run.
4. Build the project and flash it to the board from Keil. The README does not describe this step or name a debug probe.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/sikaxn/RoboMentors_Board/blob/master/README.md) | Parts list, how to select an exercise, and lists of finished and planned functions (Chinese) |
| [`Project/`](https://github.com/sikaxn/RoboMentors_Board/tree/master/Project) | Keil project; open `RoboMentors_Board.uvprojx` |
| [`User/`](https://github.com/sikaxn/RoboMentors_Board/tree/master/User) | User source folder; its contents were not listed for this note |
| [`Inc/`](https://github.com/sikaxn/RoboMentors_Board/tree/master/Inc) | By its name, header files; its contents were not listed for this note |
| [`keilkilll.bat`](https://github.com/sikaxn/RoboMentors_Board/blob/master/keilkilll.bat) | Batch script; by its name, likely removes Keil build files. Read it before running |

## Good to know

- Exercises cover GPIO, PWM (RGB LED, servo, buzzer), UART send and receive, CAN, IMU, photoelectric and Hall sensors, motor speed and direction, PID, and remote control.
- The last chassis exercise drives forward, backward, turns left and right, and strafes left and right, with PID.
- The library index reports that the standalone PID exercise is buggy and advises using `pid.c` instead.
- The library index reports that the low-level code is a prebuilt `.lib`, so you cannot read or change that layer from this repository.
- The exercises follow a Harbin Institute of Technology video course, linked in the README on bilibili and icourse163. The README also thanks DJI RoboMaster and the Harbin University of Science and Technology team.
- The README says the board works with M3508, M2006 and GM6020 motors and the RoboMaster remote, and talks over serial to a Jetson Nano, Raspberry Pi or DJI Manifold. No exercise specific to these computers is listed.
- The README calls the RoboMentors board open source but lists its kit as not yet on sale. No schematic or PCB folder appears at the top level.
- No license is stated. The last change is dated 2019-12-14, so expect no updates.
- The README gives no wiring diagram, CAN IDs, PID gains, flashing instructions or test results.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
