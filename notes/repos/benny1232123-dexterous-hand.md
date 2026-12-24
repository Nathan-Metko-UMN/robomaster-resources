# Dexterous Hand / GM6020 gripper: rotation firmware for the Damiao STM32H723 board

<!-- source: https://github.com/benny1232123/dexterous-hand -->
<!-- section: embedded/drivers -->
<!-- about: Keil firmware for the Damiao STM32H723 board that turns a gripper between two poses with one GM6020, using a 1 kHz angle and speed loop and VOFA+ telemetry. -->

Firmware that rotates a gripper or wrist between a horizontal and a vertical pose with one GM6020 motor, using a 1 kHz angle and speed loop. It runs a single-axis test sequence with protections and USB telemetry. The README names no team, season or robot type.

[Repository](https://github.com/benny1232123/dexterous-hand) · C · license: not stated · last change 2026-12-17

## What you need

- Damiao DM-MC-Board02 (STM32H723VGT6, 24 MHz crystal, 480 MHz system clock)
- One GM6020 motor with its own 24 V supply, CAN at 1 Mbps
- ST-Link debugger (SWDIO, SWCLK, GND)
- USB-C data cable for 5 V board power and telemetry
- Keil MDK 5
- VOFA+ (README mentions 1.3.x and 1.3.10) for live plots
- Python on a PC, only for the backup jog tools

## Build and run

1. Set the GM6020 DIP switches to 1 ON, 2 OFF, 3 OFF, 4 ON (ID 1, 120 ohm terminator on). Power-cycle the motor; its green LED should blink once per second.
2. Wire CAN_H, CAN_L and a common ground between board and motor supply. On the GM6020 cable red is CAN_H and black is CAN_L. Do not feed the board's 24 V output to a motor that has its own supply.
3. Power the board by USB-C and connect the ST-Link without its 3.3 V wire.
4. Open `Gripper_GM6020/MDK-ARM/CtrBoard-H7_ALL.uvprojx` in Keil, build and download.
5. In VOFA+, open the board's COM port with the JustFloat format, then right-click the plot and tick channels 0 to 7. Channel 0 is the state: 0 idle, 1 run or hold, 2 no motor feedback, 3 stall.
6. Short-press PA15 to run horizontal, vertical, horizontal with 2 s stops, ending in a powered hold. Another short press during the run or the final hold cuts the current.
7. Hold PA15 for 1 s to go straight to vertical and hold. From there, a short press returns to horizontal and holds; a second long press returns and then releases.
8. If PA15 fails, close VOFA+ and run `tools/jog_gui.bat`, or `python tools/jog_control.py COM7` with your port. In the GUI, hold the left or right arrow key to jog at 25 deg/s; release to stop and hold.

## Where things are

| Path | What is there |
|---|---|
| [`Gripper_GM6020/`](https://github.com/benny1232123/dexterous-hand/tree/master/Gripper_GM6020) | Main firmware; start here |
| `Gripper_GM6020/App/` | Gripper and key tasks; gripper_task.c has the pose angles |
| `Gripper_GM6020/Algorithm/` | PID and Kalman filter |
| `Gripper_GM6020/Bsp/` | GM6020, CAN, key and WS2812 LED drivers |
| `Gripper_GM6020/Core/` | CubeMX-generated clock, peripheral and interrupt code |
| `Gripper_GM6020/MDK-ARM/` | Keil project and hex output |
| [`tools/`](https://github.com/benny1232123/dexterous-hand/tree/master/tools) | USB jog tools: jog_gui.py, jog_control.py, jog_gui.bat |
| [`CtrBoard-H7_ALL/`](https://github.com/benny1232123/dexterous-hand/tree/master/CtrBoard-H7_ALL) | Board vendor example that the main project was copied from |
| [`CtrBoard-H7_FDCAN/`](https://github.com/benny1232123/dexterous-hand/tree/master/CtrBoard-H7_FDCAN) | FDCAN example |
| [`Xingkun_STM32_reference/`](https://github.com/benny1232123/dexterous-hand/tree/master/Xingkun_STM32_reference) | Reference firmware |
| Folder with a Chinese name (images) | GM6020 manual and an H7 board pin diagram |

## Good to know

- The 4-pin XT30 connectors from Damiao and DJI use opposite pin orders, so a straight cable swaps CAN_H and CAN_L. Wire by label. The board's 2-pin CAN port has no ground, and its CAN transceiver does not work on ST-Link 3.3 V alone.
- For another mechanism, measure both poses by hand and set `HOME_ANGLE_DEG` (116.00) and `VERT_ANGLE_DEG` (212.96) separately. Hand positioning repeats only to about 6 deg. A comment in gripper_task.c still says 121.00; the macro is correct.
- Gains are tuned for the author's load. Speed loop: Kp 1000 mA/rps, Ki 3, Kd 0.3, 400 mA friction feedforward. Angle loop: Kp 0.1389 rps/deg, speed damping 0.5, output limit 0.3 rps (108 deg/s).
- Current is capped at 2000 mA. The README says a motor that will not move at that current has a load above about 1.4 N·m. Loaded holding error is 1 to 2 deg.
- Protections: +/-180 deg angle limit, current cut at 80 C, stall latch after 1000 ms, and a fault after 500 ms without feedback. The motor resumes by itself when feedback returns, so keep clear of it.
- The author traced a swing of about 5 Hz at the target to a current slew limit that was too slow, not to the gains. The firmware uses 200 A/s for this reason.
- To shut down, release the motor with a short press, then turn off motor 24 V, then unplug USB-C. Another order can leave the CAN bus in an error state.
- `Core/Src/main.c` and `Bsp/can_bsp.c` contain GBK-encoded Chinese comments. Keep that encoding when saving. The project and hex file still carry the vendor example name CtrBoard-H7_ALL.
- No open-source license. The README says the vendor examples, reference project and manual belong to their authors. It also says there are no schematic or wiring source files to check the wiring notes against.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
