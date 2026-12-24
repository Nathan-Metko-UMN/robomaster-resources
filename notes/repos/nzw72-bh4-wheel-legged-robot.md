# BH4 two-wheel-legged balancing robot: STM32H7 firmware, SolidWorks CAD and BOM

<!-- source: https://github.com/NZW72/bh4-wheel-legged-robot -->
<!-- section: embedded/balance-control -->
<!-- about: STM32H723 firmware, SolidWorks 2025 CAD, BOM and setup guides for a two-wheel-legged balancing robot with five-bar legs, LQR and VMC control, and a jump demo. -->

Project files for BH4, a self-balancing robot with two five-bar legs, four joint motors and two hub motors. A student who worked on it under a senior student uploaded firmware, CAD, BOM and guides. A 9 s video shows leg motion, a jump and continued motion after landing. No RoboMaster team is named.

[Repository](https://github.com/NZW72/bh4-wheel-legged-robot) · C · license: not stated · last change 2026-11-07

## What you need

- Main controller with STM32H723VGT6
- BMI088 IMU
- 4 joint motors and 2 wheel hub motors on CAN (models not given in the README)
- Xbox controller for operator input
- Keil MDK (uVision) with ARM Compiler 6.19
- STM32H723VGTx device pack for Keil
- FreeRTOS with CMSIS-RTOS V2; CMSIS-DSP library `arm_cortexM7lfdp_math.lib` (included)
- SolidWorks 2025 or a compatible version for the CAD

## Build and run

1. Read the installation guide (.docx, Chinese file name) in `docs/` for wiring, joint zero points and CAN ID setup.
2. Set up each motor on its own, using the BH motor driver PC software manual (.docx) in `docs/`.
3. Assign CAN IDs: right front/right rear joints 1/2, left front/left rear joints 3/4, right wheel 5, left wheel 6.
4. Open `firmware/robot_main/MDK-ARM/robot_main.uvprojx` in Keil MDK, select ARM Compiler 6.19 and install the STM32H723VGTx device pack.
5. Check that assembly direction, zero points, link lengths, mass parameters and control gains match your robot, then build and flash from Keil.
6. For the first enable, support the robot so it cannot tip over and leave room for it to move. It loses all support force when the motors are disabled.
7. Before trying a jump, check the mechanical connections and the landing area.

## Where things are

| Path | What is there |
|---|---|
| `firmware/robot_main/MDK-ARM/robot_main.uvprojx` | Keil project to open first |
| `firmware/robot_main/robot_main.ioc` | STM32CubeMX pin and peripheral configuration |
| `firmware/robot_main/Core/Work/APP/Src/chassis_task.c` | Balance, leg length, turning and jump state control |
| `firmware/robot_main/Core/Work/APP/Src/vmc.c` | Five-bar leg kinematics and VMC force mapping |
| `firmware/robot_main/Core/Work/APP/Src/INS_task.c` | IMU attitude estimation |
| `firmware/robot_main/Core/Work/APP/Src/observe_task.c` | Body speed estimation |
| `firmware/robot_main/Core/Work/BSP/` | Drivers for CAN, motors and remote control |
| [`mechanical/`](https://github.com/NZW72/bh4-wheel-legged-robot/tree/main/mechanical) | SolidWorks 2025 assembly and parts, plus the original BOM, in subfolders with Chinese names |
| [`docs/`](https://github.com/NZW72/bh4-wheel-legged-robot/tree/main/docs) | Assembly guide, motor software manual, HTML PC tool and `demo.mp4` |
| [`VALIDATION.md`](https://github.com/NZW72/bh4-wheel-legged-robot/blob/main/VALIDATION.md) | What was and was not checked before upload |
| [`SOURCE_MANIFEST.json`](https://github.com/NZW72/bh4-wheel-legged-robot/blob/main/SOURCE_MANIFEST.json) | SHA-256 hashes, source mapping and list of excluded files |

## Good to know

- Balance uses LQR state feedback. The gains come from polynomials fitted over leg length, so they change as the legs extend or retract.
- VMC maps leg forces to joint commands. Leg length PID, roll compensation and coordination between the two legs run alongside it.
- Attitude comes from a Mahony filter with gravity compensation. Speed comes from a Kalman filter that combines IMU acceleration with wheel speed corrected for leg motion.
- The uploader did not rebuild, flash, tune or test the hardware for this release, and did not confirm that all CAD references resolve.
- The README gives no measured performance. It says the video is not evidence of autonomous navigation, rough terrain ability or quantitative results.
- After any structure or payload change, recheck parameters and retune. The README does not derive the LQR gains; it links two Zhihu articles for study: zhuanlan.zhihu.com/p/563048952 (balancing infantry control) and /p/689921165 (speed estimation).
- The README describes no gimbal, shooter, referee system or power limit code, so expect to add these for a RoboMaster balancing infantry.
- No license covers the whole package. STM32 HAL, CMSIS and FreeRTOS keep their own licenses. Ask the author before reusing code or CAD.
- The files come from a zip supplied by a senior student, without Git history. The uploader does not claim all code, CAD or control derivations as original work.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
