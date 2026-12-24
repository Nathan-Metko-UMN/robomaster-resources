# Code tour: DM_Control_Python: Python library to drive Damiao motors from a computer over serial

<!-- source: https://github.com/cmjang/DM_Control_Python -->
<!-- section: embedded/drivers -->
<!-- about: Single-file Python library that controls Damiao motors from a computer over a serial port, with four control modes, register access and a two-motor test script. -->

A one-file Python library that sends CAN commands to Damiao motors through a serial port and decodes their feedback. It runs on Windows, Linux or macOS, not on an embedded controller. All four control modes and register access are present, with one test script. No robot-level code is included.

[Repository](https://github.com/cmjang/DM_Control_Python) · license: MIT · commit `7da9387` of 2024-12-16

## How it runs

1. `DM_Motor_Test.py` creates two `Motor` objects of type `DM4310`: motor ID 0x01 with master ID 0x11, and 0x05 with 0x15. It opens `COM8` at 921600 baud.
2. `MotorControl.__init__` in `DM_CAN.py` closes the port if it is already open and opens it again. The script then registers each motor with `addMotor`; control calls for an unregistered motor print an error and return.
3. `DM_Motor_Test.py` calls `switchControlMode` to put Motor1 in `POS_VEL` and Motor2 in `VEL`, then prints registers such as `PMAX`, `VMAX`, `TMAX` and `MST_ID` with `read_motor_param`.
4. `DM_Motor_Test.py` calls `save_motor_param` on both motors, which writes parameters to motor flash, then `enable`. In `DM_CAN.py`, `enable` sends command 0xFC, waits 0.1 s and reads the reply.
5. The test loop runs 10000 times with a 1 ms sleep. Motor1 gets `control_Pos_Vel` with a sine target of +/-8 and velocity 30; Motor2 gets `control_Vel` with a sine of +/-8.
6. `DM_CAN.py` packs 8 data bytes per command. MIT mode uses the motor ID as CAN ID; position-velocity adds 0x100, velocity adds 0x200 and force-position adds 0x300. A 30-byte serial frame template carries them.
7. After each command, `recv` in `DM_CAN.py` joins leftover bytes with whatever the port holds, splits it into packets and passes them to `__process_packet`.
8. `__process_packet` in `DM_CAN.py` finds the motor by CAN ID, scales the raw values with `Limit_Param` and stores them. Read them with `getPosition`, `getVelocity` and `getTorque`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/cmjang/DM_Control_Python/blob/7da93877ba844d9587149d6f3a6385453aa8379f/README.md) | English guide: set-up, enabling, the four control modes, register reads and writes, and a register table |
| [`DM_Motor_Test.py`](https://github.com/cmjang/DM_Control_Python/blob/7da93877ba844d9587149d6f3a6385453aa8379f/DM_Motor_Test.py) | Example for two DM4310 motors: mode switch, register prints, save to flash, enable, sine loop |
| [`DM_CAN.py`](https://github.com/cmjang/DM_Control_Python/blob/7da93877ba844d9587149d6f3a6385453aa8379f/DM_CAN.py) | The whole library. Start with class `Motor`: IDs, motor type, last position, velocity and torque, and cached registers |
| DM_CAN.py: MotorControl | Serial port handling, `Limit_Param` scaling table, control functions, enable, disable, zeroing and packet parsing |
| DM_CAN.py: helper functions | `float_to_uint`, `uint_to_float`, `float_to_uint8s`, `is_in_ranges` and other byte conversions |
| DM_CAN.py: enums at the end | `DM_Motor_Type` (12 motors), `DM_variable` (register addresses) and `Control_Type` (4 modes) |
| [`requirements.txt`](https://github.com/cmjang/DM_Control_Python/blob/7da93877ba844d9587149d6f3a6385453aa8379f/requirements.txt) | Python packages to install; the README names `serial` and `numpy` |
| [`README_zh.md`](https://github.com/cmjang/DM_Control_Python/blob/7da93877ba844d9587149d6f3a6385453aa8379f/README_zh.md) | Chinese README |
| [`LICENSE`](https://github.com/cmjang/DM_Control_Python/blob/7da93877ba844d9587149d6f3a6385453aa8379f/LICENSE) | MIT license |

## To run it on your robot

- Serial port: change `COM8` in `DM_Motor_Test.py` to your port name. The baud rate there is 921600.
- Motor IDs: set the motor ID and master ID in each `Motor(...)` call to match the values stored in the motor. The README requires a unique master ID that is not 0x00.
- Motor type: choose the right `DM_Motor_Type`. It selects the row of `Limit_Param` in `DM_CAN.py` used to scale MIT commands and all feedback.
- Scaling limits: compare the motor's `PMAX`, `VMAX` and `TMAX` registers with its `Limit_Param` row in `DM_CAN.py`. For `DM4310` the row is 12.5, 30 and 10. A mismatch gives wrong positions, velocities and torques.
- Gains: MIT mode takes `kp` from 0 to 500 and `kd` from 0 to 5 on every `controlMIT` call. The README example uses 50 and 0.3; choose values for your own load.
- Motion targets: the sine of +/-8 and the velocity of 30 in `DM_Motor_Test.py` are example values with no travel limits in the script. Reduce them before testing on a joint with hard stops.
- Old motor firmware: use `enable_old` with the control mode instead of `enable`, as the README describes.

## Worth reusing

- `DM_CAN.py` works alone: copy it into a project. It needs `numpy`, plus an open `serial.Serial` object from pyserial that you pass in.
- The bit packing in `controlMIT` and unpacking in `__process_packet` are a compact reference for writing a Damiao driver in another language.
- `Limit_Param` with `DM_Motor_Type` gives position, velocity and torque ranges for 12 Damiao motor types.
- `DM_variable` lists register addresses by name, and `is_in_ranges` tells which are integers and which are floats.
- `DM_Motor_Test.py` can become a bench tool to check IDs and registers if you remove the mode switch, save, enable and motion parts.

## Watch out

- `LIMIT_MIN_MAX` in `DM_CAN.py` does not clamp: it changes a local variable and returns nothing. Out-of-range values to `controlMIT` are encoded wrongly, so clamp them in your own code.
- `DM_Motor_Test.py` calls `save_motor_param` on every run, after changing the control modes, so it writes to motor flash each time. Remove those lines if you do not want the settings stored.
- The test script moves both motors without a prompt and never calls `disable`. It only closes the serial port at the end, and has no handler for errors or Ctrl+C.
- `recv` reads only the bytes already waiting and does not wait for a reply. The state read just after a command can therefore be from an earlier reply, and nothing marks it as old.
- Feedback parsing keeps only position, velocity and torque. The other bytes are not decoded into temperature or fault values, so the library gives no warning of a motor fault.
- `control_pos_force` uses scaled units: velocity is rad/s times 100, and current is 0 to 10000 as a fraction of the motor's maximum. The README example of 1000 and 100 means 10 rad/s and 1% current.
- `enable_old` adds 4 per mode step to the motor ID; the control functions add 0x100. MIT is unaffected, but `POS_VEL` on motor 0x01 sends to 0x05, which may be another motor's ID. Test it on one motor alone first.
- About 5600 characters of `DM_CAN.py` were not shown for this tour, including the bodies of `addMotor`, `switchControlMode`, `read_motor_param` and `save_motor_param`. Read them for retries and timing.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
