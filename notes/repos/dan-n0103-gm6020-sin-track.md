# GM6020-sin-track: GM6020 sine position and speed tracking on STM32F4 (Oct 2026)

<!-- source: https://github.com/dan-n0103/GM6020-sin-track -->
<!-- section: embedded/drivers -->
<!-- about: STM32F4 firmware that makes one GM6020 follow sine position or speed curves over CAN, with a watchdog, PC tests, a Python simulation and C board tuning notes. -->

Firmware that makes one GM6020 motor follow a sine position curve or a sine speed curve over CAN, with a watchdog. It is one person's embedded control assessment, part 1, not robot code. It ran on a RoboMaster C board on 2026-10-18. Team and author are not named.

[Repository](https://github.com/dan-n0103/GM6020-sin-track) · C++ · license: not stated · last change 2026-10-18

## What you need

- RoboMaster C board (STM32F407IGH6, used in the real test) or an STM32F427IIH6 board
- One GM6020 motor, ID 1, with 24 V supply
- CAN1 on PD0/PD1 at 1 Mbps, with a CAN transceiver and 120 ohm termination at both ends
- SWD probe: ST-Link, J-Link or CMSIS-DAP
- arm-none-eabi-gcc 10 or newer (author used 13.3.1)
- CMake 3.22 or newer and Ninja 1.10 or newer; a PowerShell build script works without CMake
- STM32Cube FW_F4 V1.28.0
- STM32CubeProgrammer 2.10 or newer; Ozone (author used V3.26) for live plots
- Host g++ for the PC tests; Python with only the standard library for the simulation

## Build and run

1. Put STM32Cube FW_F4 V1.28.0 in the default `%USERPROFILE%/STM32Cube/Repository` folder, or pass `-DSTM32CUBE_FW_DIR=<path>` to CMake.
2. Optional PC check: in `firmware/tests` run `powershell -ExecutionPolicy Bypass -File run_tests.ps1`. It should end with 59 passed, 0 failed.
3. In `firmware/Core/Src/ControlTask.cpp` set `kMotorId`, `kUseCurrentMode` (true sends 0x1FE, false sends 0x1FF), `kDemoAutoSwitch` and `kUsePositionMode`. For a first power-up keep `kVoltageNormLimit` at about 0.3.
4. In `firmware` configure: `cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake`. Add `-DARM_TOOLCHAIN_DIR=<path>` if gcc is not in PATH.
5. Build with `cmake --build build`, or skip CMake and run `powershell -ExecutionPolicy Bypass -File build_manual.ps1`. Check that the build targets your chip (F407 or F427).
6. Flash: `STM32_Programmer_CLI.exe -c port=SWD -w build\GM6020_SinTrack.hex -v -rst`. Power and flash the board first, then connect the motor and switch on 24 V.
7. To see the curves, load the `.elf` in Ozone and sample `g_dbg_pos_ref`, `g_dbg_pos_act`, `g_dbg_vel_ref` and `g_dbg_vel_act`. UART4 (PA0/PA1, 115200 baud) also prints telemetry at 20 Hz.

## Where things are

| Path | What is there |
|---|---|
| `firmware/Core/Src/ControlTask.cpp` | Main work: sine reference, cascaded PID, CAN filter and send/receive, all tuning constants, debug variables |
| `firmware/Core/Src/Gm6020.cpp` | GM6020 driver: CAN encode/decode and multi-turn angle; supplied by the instructor, first-frame bug fixed here |
| `firmware/Core/Src/Pid.cpp` | PID controller supplied by the instructor |
| `firmware/Core/Src/main.c` | Clock and peripheral setup, main loop, watchdog refresh |
| `firmware/Core/Src/log.c` | UART telemetry and the check that the control loop is still alive |
| `firmware/Core/Src/stm32f4xx_it.c` | Interrupt entries and a HardFault recorder that stores fault registers in global variables |
| `firmware/tests/test_driver.cpp` | 59 PC-side checks of CAN packing, multi-turn angle and PID |
| `firmware/build_manual.ps1` | Build script that does not need CMake |
| `sim/sim_gm6020.py` | Offline closed-loop simulation and frequency-domain tuning |
| `sim/docs/index.html` | Simulation plots, viewable in a browser |
| [`docs/`](https://github.com/dan-n0103/GM6020-sin-track/tree/main/docs) | Three Chinese notes: task breakdown, what to learn, schedule |

## Good to know

- Check the motor's mode first. The test motor was in current mode and ignored 0x1FF voltage frames, although CAN showed no errors. It needed 0x1FE with a range of +/-16384. An ACK does not prove that the motor obeys the command.
- Final gains on hardware (current mode): position Kp 10, Ki 3; speed loop Kp 0.008, Ki 0.12 in position mode and Kp 0.010 in speed mode. Speed Kp 0.020 oscillated at +/-31 rad/s. The simulated voltage-mode gains (speed Kp 0.085, Ki 1.27) did not carry over.
- Position default is +/-1 rad at 0.25 Hz. The README reports good position tracking once settled, but gives no hardware error figure. Speed ripple was about +/-5 to 9 rad/s, blamed on 1 rpm feedback steps and cogging torque.
- Speed mode tracked well only at high speed: 22 to 34 rad/s, with error under 2%. At 0 to 10 rad/s it oscillated or the motor did not move. With `kDemoAutoSwitch` true, modes alternate every 25 s; set it false to let `kUsePositionMode` decide.
- The control loop runs at 1 kHz in the TIM6 interrupt. The main loop feeds the watchdog only while that loop's heartbeat advances, so a dead control interrupt stops feeding after 200 ms; the watchdog timeout is about 1 s.
- Two faults worth checking in your own code: the supplied driver was off by one full turn if the first angle reading was above half a turn, and an F407 linker script with 192 KB RAM instead of 128 KB caused a HardFault at start.
- The README contradicts itself. It names the F427 as the C board chip, but the hardware test lists the F407. Speed Ki is given as 0.001 and 0.010, and the limits section still says the gains are untested on hardware. Trust the code.
- The F407 output folder `build_manual_F407` is mentioned, but the README does not explain how to select the F407 in either build method.
- It drives one motor only (ID 1). Others need code changes; IDs 1 to 4 share one control frame. Bus error recovery is basic. No license is stated, so ask the author before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
