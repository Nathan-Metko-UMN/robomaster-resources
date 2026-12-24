# Daniel-sjy/RoboMaster: mecanum infantry firmware with supercapacitor power control

<!-- source: https://github.com/Daniel-sjy/RoboMaster -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 firmware for a mecanum infantry chassis with a power prediction model, buffer energy PID, three supercapacitor modes and forced recharge below 20 J. -->

Embedded control firmware for a mecanum wheel infantry robot on an STM32F407. The README covers mainly chassis power: a torque and speed power model, a PID on buffer energy, and three supercapacitor modes. Team and season are not stated. No test results or completion status are given.

[Repository](https://github.com/Daniel-sjy/RoboMaster) · C · license: not stated · last change 2025-10-13

## What you need

- STM32F407 main controller (exact board not stated)
- Mecanum wheel chassis (motor and ESC models not stated)
- Supercapacitor module that accepts an input power target (model and protocol not stated)
- Referee system, used as the source of the chassis power limit
- Remote control with a right-hand three-position switch (`sw_r`)
- CMake (version not stated)
- OpenOCD, implied by `openocd.cfg`
- STM32CubeMX to open `RoboMaster.ioc` (version not stated)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Daniel-sjy/RoboMaster/blob/main/README.md) | Power model, mode table and forced recharge logic, in Chinese |
| [`applications/`](https://github.com/Daniel-sjy/RoboMaster/tree/main/applications) | Main tasks: `control_task.cpp`, `servo_task.cpp`, `plot_task.cpp`, `led_task.cpp`, `buzzer_task.cpp`. The README also lists can, motor, pid_train and uart modules |
| [`sp_middleware/`](https://github.com/Daniel-sjy/RoboMaster/tree/main/sp_middleware) | Middleware folder; the README does not describe it |
| [`RoboMaster.ioc`](https://github.com/Daniel-sjy/RoboMaster/blob/main/RoboMaster.ioc) | STM32CubeMX project with the pin and peripheral setup |
| [`CMakeLists.txt`](https://github.com/Daniel-sjy/RoboMaster/blob/main/CMakeLists.txt) | Top-level build definition |
| [`CMakePresets.json`](https://github.com/Daniel-sjy/RoboMaster/blob/main/CMakePresets.json) | CMake configure and build presets |
| [`cmake/`](https://github.com/Daniel-sjy/RoboMaster/tree/main/cmake) | CMake support files |
| [`openocd.cfg`](https://github.com/Daniel-sjy/RoboMaster/blob/main/openocd.cfg) | OpenOCD configuration for flashing and debugging |
| [`STM32F407XX_FLASH.ld`](https://github.com/Daniel-sjy/RoboMaster/blob/main/STM32F407XX_FLASH.ld) | Linker script for the STM32F407 |
| [`Src/`](https://github.com/Daniel-sjy/RoboMaster/tree/main/Src) | Source folder at the top level, next to the headers in `Inc/` |

## Good to know

- Predicted chassis power = sum(torque x speed) + K1 x sum(torque^2) + K2 x sum(speed^2) + K3. The README gives no values for K1, K2 or K3 and no fitting method, so expect to identify them for your own motors.
- A PID holds supercapacitor buffer energy at 20 J (`PID_TARGET_ENERGY`). Its output lowers the base power taken from the referee system limit so that energy can be recovered.
- Switch UP, burst: above 20 J of buffer energy the chassis gets 120 W extra (`BURST_COMPENSATION`) and the capacitor discharges. If over the limit, torque is recalculated for each motor separately.
- Switch MID, conservative: available power is the referee limit minus a 5 W `SAFETY_MARGIN` and the PID correction. If over the limit, one common factor K scales down all motor torques.
- Switch DOWN, recharge: all motor commands are set to zero and the supercapacitor input target is set to the full referee system power limit.
- Forced recharge overrides UP and MID. It starts below 20 J (`E_MIN_THRESHOLD`), caps the chassis at 50 W (`HARD_LIMIT_POWER`) and ends at 60 J (`E_RECOVER_THRESHOLD`).
- The PID target and the forced recharge entry threshold are both 20 J, so normal regulation may sit at the edge of forced recharge. Check this before reusing the values.
- The README has no build, flash, wiring or CAN ID instructions, and does not describe gimbal, shooter or auto-aim code. The CMake and OpenOCD files are the only build and flash clues.
- No license is stated, so reuse terms are unknown; ask the author. The repository was created 2025-10-01 and last changed 2025-10-13.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
