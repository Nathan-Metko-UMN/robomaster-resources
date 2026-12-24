# USBCAN_M3508: Python driver for M3508 motors over a Damiao USB-to-CAN adapter

<!-- source: https://github.com/lxhai0621/USBCAN_M3508 -->
<!-- section: embedded/drivers -->
<!-- about: Python library that runs M3508 motors with C620 ESCs from a PC over a Damiao USB-to-CAN adapter, with current control, PID speed control and feedback. -->

Python library that drives DJI M3508 motors with C620 ESCs from a PC through a Damiao USB-to-CAN module. It offers raw current control, PID speed control and motor feedback. It is a small two-script project by GitHub user lxhai0621, not code for a specific robot.

[Repository](https://github.com/lxhai0621/USBCAN_M3508) · Python · license: not stated · last change 2025-12-27

## What you need

- DJI M3508 motor with C620 ESC (IDs 1 to 8)
- Damiao USB-to-CAN module
- USB data cable
- PC with a USB port; the module is opened as a serial port (README examples use COM3)
- Python 3.7 or newer
- pyserial
- simple_pid

## Build and run

1. Install the libraries: `pip install pyserial simple_pid`
2. Connect the Damiao module to the PC by USB and to the C620 over CAN. Close any other program that is using the COM port.
3. Run the demos: `python m3508_example.py`. Options: 1 current control (motor turns both ways), 2 feedback readout, 3 single-shot PID speed, 4 continuous PID speed, 5 several motors at once.
4. In your own code, connect with `from m3508_driver import create_driver` and `driver = create_driver(port="COM3", baudrate=921600)`. Change the port to match your PC.
5. Register each motor with `driver.add_motor(motor_id, kp, ki, kd)`.
6. Set a target speed in RPM with `driver.set_motor_speed(motor_id, speed, continuous=True)`. A background thread then sends a PID command every 10 ms.
7. Read the motor state with `driver.get_motor_feedback(motor_id)`.
8. Finish with `driver.stop_all_motors()`, which stops all motors and zeroes the current, then `driver.disconnect()`.

## Where things are

| Path | What is there |
|---|---|
| [`m3508_driver.py`](https://github.com/lxhai0621/USBCAN_M3508/blob/main/m3508_driver.py) | Main library: `USBCANDriver`, `M3508Motor` and `MotorFeedback` classes |
| [`m3508_example.py`](https://github.com/lxhai0621/USBCAN_M3508/blob/main/m3508_example.py) | Menu with five demos |
| [`README.md`](https://github.com/lxhai0621/USBCAN_M3508/blob/main/README.md) | API tables and setup notes, in Chinese |
| [`USB2CAN_2.0.0.3.exe`](https://github.com/lxhai0621/USBCAN_M3508/blob/main/USB2CAN_2.0.0.3.exe) | PC program for the USB-to-CAN module |
| C620 manual (PDF, Chinese file name) | RoboMaster C620 ESC user guide V1.01 in Chinese, English and Japanese |
| USB-to-CAN frame format (XLSX, Chinese file name) | Protocol document for the adapter |
| USB-to-CAN software tutorial (PDF, Chinese file name) | How to use the PC program |

## Good to know

- With the default `continuous=False`, `set_motor_speed` sends one command only, so your code must call it in a loop. With `continuous=True` the library runs the loop in a background thread.
- Current commands range from -16384 to 16384. The README gives no unit for this range, so check the C620 manual in the repository before converting to amps.
- Feedback speed is motor RPM, before the gearbox. Use `get_output_speed()` on the motor object for gearbox output speed.
- Feedback includes angle (0 to 360 degrees), speed, current in mA, raw torque current, temperature in Celsius and multi-turn position.
- The README lists only current and speed control. It describes no position control mode, although multi-turn position is reported.
- Default PID gains are deliberately conservative. The README says to tune them for your actual load.
- Motor IDs 1 to 8 map to CAN IDs 0x201 to 0x208. The default serial baud rate of 921600 matches the adapter.
- The README gives no wiring diagram, CAN termination advice, test results or statement of which operating systems were tested.
- No license is stated, so reuse terms are unclear. The repository was created on 2025-12-26 and last changed on 2025-12-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
