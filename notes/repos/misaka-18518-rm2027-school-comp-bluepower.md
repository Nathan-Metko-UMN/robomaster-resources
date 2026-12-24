# BluePower campus contest robot firmware for the DJI Type C board (season 2027)

<!-- source: https://github.com/Misaka-18518/RM2027_School_Comp_BluePower -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 firmware for a 2027 campus contest robot with a mecanum chassis, field-oriented driving, an M2006 vertical slide, a servo front-back slide and a servo gripper. -->

Embedded control code for a RoboMaster 2027 campus contest robot by BluePower: mecanum chassis, vertical slide, servo-driven front-back slide and two-servo gripper. The listed features are implemented, but slide and gripper limits were still being tuned. No shooter, gimbal or auto-aim is described.

[Repository](https://github.com/Misaka-18518/RM2027_School_Comp_BluePower) · C · 2027 · license: AGPL-3.0 · last change 2026-11-27

## What you need

- DJI RoboMaster Type C board (STM32F407IGH6, 168 MHz) with onboard BMI088 IMU
- 4 M3508 motors with C620 ESCs on CAN1, IDs FL=1, FR=2, BL=3, BR=4, mecanum wheels
- 1 M2006 motor with C610 ESC on CAN1, ID 5, for the vertical slide
- 4 PWM servos, 270 degree type: 2 for the gripper (SERVO_ID_1 and 2), 2 mirrored for the front-back slide (SERVO_ID_3 and 4)
- WFLY ET08 transmitter and RF206S receiver, W.BUS output into the board's DBUS port
- External 5-6 V BEC for the gripper servos, sharing ground with the board (recommended)
- Keil MDK on Windows, or CMake with arm-none-eabi-gcc on macOS, Linux or Windows
- ST-Link for SWD flashing, or Micro-USB for DFU

## Build and run

1. Set motor IDs, wheel geometry, servo IDs and slide and gripper limits in `userCode/Inc/Config.h`. For slide or gripper tests, set `CHASSIS_DISABLE` to 1 to force wheel output to 0.
2. On the ET08, assign SB to CH5, SC to CH6, SA to CH7, SD to CH8, and change the CH2 source from J3 to the LD knob for the gripper.
3. Build with Keil: open `MDK-ARM/RM_Frame_C.uvprojx` and compile.
4. Or build with CMake, with `arm-none-eabi-gcc` in PATH: `cmake -S . -B build`, then `cmake --build build -j`. Output is `build/RM_Frame_C.elf`, `.hex` and `.bin`.
5. Flash over SWD (connector J8) with ST-Link and STM32CubeProgrammer or OpenOCD, or bridge the BOOT header and flash the `.bin` over USB with `dfu-util` or STM32CubeProgrammer.
6. Before the first run, detach the front-back slide linkages and test servo direction with small moves. Jog the vertical slide briefly to confirm `SLIDE_LIFT_DIR`.
7. Put the vertical slide at its lowest point, then flip SD down to zero the slide and IMU heading. Release SD and center SB and SC to re-enable the slides.
8. Drive: SA up is field-oriented, SA down is robot-oriented. SB moves the vertical slide, SC the front-back slide, LD the gripper. SD down is the emergency stop.

## Where things are

| Path | What is there |
|---|---|
| `userCode/Inc/Config.h` | All tunable parameters: geometry, IDs, PID, switch mapping, IMU, slides, gripper, debug output |
| `userCode/tasks/Src/ChassisTask.cpp` | Mecanum inverse kinematics |
| `userCode/tasks/Src/ControlTask.cpp` | Drive modes, stick and switch handling, slide re-enable lock |
| UserTask.cpp (under userCode/tasks/) | Slide and gripper control, servo setup and software protection |
| `userCode/devices/Src/Motor.cpp` | Motor ID configuration and conflict checks |
| `userCode/devices/` | Device layer: motors, servos, remote control, BMI088 IMU |
| `MDK-ARM/RM_Frame_C.uvprojx` | Keil project |
| [`CMakeLists.txt`](https://github.com/Misaka-18518/RM2027_School_Comp_BluePower/blob/main/CMakeLists.txt) | CMake build script |
| [`RM_Frame_C.ioc`](https://github.com/Misaka-18518/RM2027_School_Comp_BluePower/blob/main/RM_Frame_C.ioc) | STM32CubeMX project for pins and peripherals |
| [`documents/`](https://github.com/Misaka-18518/RM2027_School_Comp_BluePower/tree/main/documents) | Design and debugging notes |

## Good to know

- No physical limit switches are used. The vertical slide relies on a 7290 degree soft limit plus a stall check that stops it if the encoder moves under 0.5 degrees in 250 ms.
- The 7290 degree limit is 193.6 degrees above the last measured top (7096.38 degrees), and 300 RPM is untested with the current limits. Keep a hand on SD; the README says to return to 6810 or lower if it hits the stop.
- Vertical slide zero is wherever the motor sits at power-up, reset or flashing. If that is not the bottom, the soft limit shifts too. Lower the slide and flip SD down before raising it.
- The vertical slide speed loop is P-only (KP 150) with a 10 A limit, so speed drops under load. In an earlier version, a 12.66 RPM target near the top gave too little current to move and tripped the stall check, so the approach speed now has a 45 RPM minimum.
- The front-back slide is open loop: its target angle moves at 150 degrees/s with no position feedback. The target returns to 0 degrees at power-up or SD reset. Center SC only freezes the target; SD down or signal loss cuts servo power.
- At power-up the gripper moves to its open angle, 225 degrees. The open and close (30 degrees) angles are still being tuned. Cut power at once if a servo buzzes or pushes against a stop. LD raw range was measured at about 353 to 1907; recalibrate for another transmitter.
- The gripper uses CH2, so the left stick's vertical axis has no function. Setting `USE_LEFT_STICK_TRANSLATION` to 1 conflicts with it and is blocked by a compile error.
- The robot stops after 100 ms without a remote control frame. USB serial debug prints channel values and wheel motor target, feedback and current at 50 Hz.
- License is AGPL-3.0, inherited from the DJI campus contest training framework it modifies. The repository has code only, no mechanical design. The README does not name a university.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
