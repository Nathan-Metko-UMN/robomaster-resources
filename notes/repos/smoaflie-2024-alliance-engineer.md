# 2024_Alliance_Engineer: STM32H723 engineer robot firmware, Alliance (NJUST), RM2024

<!-- source: https://github.com/Smoaflie/2024_Alliance_Engineer -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32H723 firmware for Alliance's RM2024 engineer robot, with drag-to-teach arm sequences saved to flash and a UI that resends changed items automatically. -->

Embedded firmware for the RM2024 engineer robot of team Alliance, Nanjing University of Science and Technology, in its repechage version. It is modified from HNU YueLu's basic_framework and controls the arm, air pumps, chassis, gimbal and operator UI. It was used in matches; the authors list problems with UI strings and arm smoothness.

[Repository](https://github.com/Smoaflie/2024_Alliance_Engineer) · C · Alliance (Nanjing University of Science and Technology) · 2024 · license: README: exchange between RoboMaster teams only, no commercial use · last change 2024-09-18

## What you need

- STM32H723VG main controller (from linker script and startup file names)
- FreeRTOS with CMSIS-RTOS V2 (included)
- STM32H7xx HAL drivers and CMSIS (included)
- STM32 USB Device Library, CDC class (included)
- Remote controller for teach mode and auto mode selection
- RoboMaster referee system link for the UI

## Where things are

| Path | What is there |
|---|---|
| [`application/arm/auto_mode_.h`](https://github.com/Smoaflie/2024_Alliance_Engineer/blob/master/application/arm/auto_mode_.h) | State machine for automatic arm modes and the format of the stored key frames; one of two files the authors call worth reading |
| [`application/UI/UI_interface.c`](https://github.com/Smoaflie/2024_Alliance_Engineer/blob/master/application/UI/UI_interface.c) | UI layer: UI instances, change detection and automatic resend; the other file the authors recommend |
| [`application/UI/UI_user_defined.h`](https://github.com/Smoaflie/2024_Alliance_Engineer/blob/master/application/UI/UI_user_defined.h) | Lets the operator edit UI items with keys and save them to on-chip flash |
| [`application/cmd/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/application/cmd) | Main decision code that sends states to the other apps; also flash writing (flashtask.c/.h) and the video link receiver (vision_rec.h) |
| [`application/arm/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/application/arm) | Arm control logic; decode.h (first inverse kinematics) and garbage.c are abandoned code |
| [`application/airpump/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/application/airpump) | Control of air pumps and pneumatic push rods |
| [`application/chassis/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/application/chassis) | Chassis control |
| [`application/robot_def.h`](https://github.com/Smoaflie/2024_Alliance_Engineer/blob/master/application/robot_def.h) | Robot parameters, in the style of the HNU YueLu framework |
| [`application/test/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/application/test) | Debug task; defining ROBOT_TEST stops the other tasks from running |
| [`auto_mode_memory_data/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/auto_mode_memory_data) | 20 files; by the name, saved automatic mode data. The README does not describe them |
| [`.Doc/`](https://github.com/Smoaflie/2024_Alliance_Engineer/tree/master/.Doc) | 8 documents: architecture and development guide, PID tuning, bug finding, VSCode with Ozone, dos and don'ts |
| [`basic_framework.ioc`](https://github.com/Smoaflie/2024_Alliance_Engineer/blob/master/basic_framework.ioc) | STM32CubeMX project file with the pin and peripheral setup |

## Good to know

- The README has no build, flash or wiring steps. The files include EIDE, STM32CubeIDE, VSCode and Ozone (debug.jdebug) project files, plus an arm operation guide in the top folder. The robot's full design is in a separate forum report that the README names but does not link.
- Teach mode: started from the remote, it records the arm's path as it is dragged from its current position. Key frame actions (pause, pump on/off, delay) are set by remote. The result can be replayed, then discarded or saved over an existing mode in flash.
- The team says a new ore pickup sequence takes a few minutes to teach on the official field during practice, which corrects for field tolerances. Tuning parameters afterwards can make it faster.
- Teach mode relies on long delays between key frames to stay accurate, so the arm moves jerkily. The authors suggest better key frame recording and compensation for amplified sway at the arm tip.
- Each UI item is an instance. A periodic task compares it with the last data sent and resends it if changed, with settable priority and resend rate. Changing a number takes one line of code.
- Known UI fault: strings can only be sent one per packet, and their refresh rate was set to 0, so strings lost in a match did not come back.
- Apps exchange data only through the message_center publish/subscribe module. Each device has a watchdog that is fed on received data and normally reports an error when it times out.
- The robot had 14 automatic modes, and the team counted 10 even after cutting the list to a minimum. Each has an ID chosen with the remote's switches and shown by the board LED color.
- No license file for the team's code. The README limits use to exchange between RoboMaster teams and bans commercial use. Other branches: hardware-encoder, hardware-relay (22 channels), custom (custom controller), u3d (Unity arm kinematics).

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
