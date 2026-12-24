# ControlHardware-USBIMU: STM32G431 USB IMU module firmware, GKD (UCAS)

<!-- source: https://github.com/GKD-RM-Lab/ControlHardware-USBIMU -->
<!-- section: embedded/state-estimation -->
<!-- about: STM32G431 firmware for a USB IMU module that sends fused Euler angles to a NUC at 1 kHz and drives 4 PWM servos and a laser; no board files. -->

Firmware for a USB IMU module that fuses 9-axis data on the chip and streams yaw, pitch and roll to a NUC onboard computer. It also drives 4 PWM servos and a red-dot laser. Written by team GKD for an rm-controls embedded control setup. IMU streaming is described as working; the hardware ID and version query is unfinished.

[Repository](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU) · C · GKD (University of Chinese Academy of Sciences) · license: not stated · last change 2026-05-30

## What you need

- Module with STM32G431CBU6 MCU
- LSM6DSO IMU (accelerometer and gyroscope)
- MMC5603 magnetometer
- ST-Link programmer (used by the flash command)
- Onboard computer with USB (README names a NUC)
- gcc-arm-none-eabi, make, openocd (no versions given)
- STM32CubeMX (optional)
- Optional loads: up to 4 PWM servos and 1 red-dot laser

## Build and run

1. Install `gcc-arm-none-eabi`, `openocd` and `make`.
2. Build from the repository root: `make -j6`
3. Connect an ST-Link and flash: `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg -c "program build/RMCONTROL-G431.bin 0x08000000 verify" -c "reset run" -c "exit"`
4. Set the module's DIP switch before power-up. The firmware reads it once at boot to choose the USB product ID.
5. Connect USB to the onboard computer and open the virtual serial port. Angle frames arrive at 1 kHz by default.
6. Parse frames as: head `0x5A`, command ID, length of the whole packet, data, tail `0x9C`. Angle frames use ID `0x01` with floats yaw, pitch, roll.
7. Send commands in the same framing: `0x02` report rate (uint16, Hz), `0x03` PWM duty (4 x uint16), `0x04` laser switch (uint8).

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/blob/master/readme.md) | Build commands, packet structs and task layout (Chinese) |
| [`application/`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/tree/master/application) | Main C++ code: `LSM6DSO_Task.cpp` reads the sensors, `EKF_fusion.cpp` computes Euler angles, `USB_VCP_Task.cpp` handles USB serial |
| `Core/Src/app_freertos.c` | Creates the FreeRTOS tasks |
| [`Core/`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/tree/master/Core) | Core firmware code, including the modified `main.c` that sets the USB product ID from address GPIO pins |
| `USB_Device/App/usbd_cdc_if.c` | USB receive callback `CDC_Receive_FS`, redirected to `USB_VCP_Task.cpp` |
| [`RMCONTROL-G431.ioc`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/blob/master/RMCONTROL-G431.ioc) | STM32CubeMX project file; open it to check the pin configuration |
| [`X-CUBE-MEMS1/`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/tree/master/X-CUBE-MEMS1) | Folder named after ST's MEMS sensor software package |
| [`Makefile`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/blob/master/Makefile) | Build file used by `make -j6` |
| [`flash.sh`](https://github.com/GKD-RM-Lab/ControlHardware-USBIMU/blob/master/flash.sh) | Shell script, by its name for flashing; the README does not describe it |

## Good to know

- The file list shows no schematic, PCB or BOM, and the README links none. You need the team's board or your own compatible design.
- One EKF fusion step takes 600 us at 168 MHz, so the README puts the theoretical maximum near 1.6 kHz. The default report rate is 1 kHz.
- Fusion uses the MotionFx library on the MCU. The angle frame carries only yaw, pitch and roll: no raw gyro or accelerometer values, timestamp or checksum.
- The FreeRTOS tick is set to 10000 Hz, so `vTaskDelay(1)` waits 0.1 ms, not the usual 1 ms. Check all delays when you add or port code.
- Command `0x05` (hardware ID and firmware version query) is defined but marked as an unfinished TODO.
- The GitHub description also mentions DBUS forwarding, but the README gives no DBUS packet or task. Check the source before relying on it.
- The README does not give angle units, axis directions, PWM frequency or duty scaling, magnetometer calibration steps, or drift and accuracy results.
- No host-side driver or ROS node is described. Expect to write the serial parser from the packed structs in the README.
- No license is stated, so reuse terms are unclear; ask the team. The repository was created 2025-03-22 and last changed 2026-05-30.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
