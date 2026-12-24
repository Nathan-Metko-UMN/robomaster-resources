# Code tour: underlying_driver: C++ CAN motor drivers for the RoboMaster Type C board, 2024

<!-- source: https://github.com/Tessia-Gabriel/underlying_driver -->
<!-- section: embedded/drivers -->
<!-- about: C++ CAN motor drivers for DJI, DAMIAO, LK and Haitai motors on the Type C board, with one shared base class, a PID class and test tasks. -->

A C++ driver layer for DJI, DAMIAO, LK, Haitai and PWM motors, plus CAN and PID classes, on the Type C board (STM32F407) with FreeRTOS. It is a base to build on, not robot code: it has test tasks only, with no chassis, gimbal, remote control or referee system code.

[Repository](https://github.com/Tessia-Gabriel/underlying_driver) · 2024 · license: not stated · commit `a5ab267` of 2024-09-22 · [README notes](../repos/tessia-gabriel-underlying-driver.md)

## How it runs

1. `Core/Src/main.c` sets up clocks, GPIO, `CAN1`, `CAN2` and `TIM1`. `bsp_can_init()` starts both buses with receive and transmit interrupts, then the FreeRTOS scheduler starts.
2. `Core/Src/freertos.c` creates one 16-entry send queue and one 3-count semaphore per CAN bus, then 10 tasks. Its task bodies are `__weak`; the real ones are in `Task/`, `BSP/` and `User_Driver/`.
3. `Task/motor_test_task.cpp` creates one `HT_motor` (`HT_8115_J9`, `hcan1`, receive ID `0x000`, send ID `0x001`, reversed). Lines for the other motor types are commented out.
4. Each CAN motor constructor registers a `can_device_receive` (`BSP/CAN_bsp.cpp`), which adds its ID to a hardware filter. It then waits for about 50 feedback frames. DM and HT motors get zero-torque frames, then an enable frame.
5. The receive interrupts in `BSP/CAN_bsp.cpp` use the matched filter number to find the device and call its callback. The callback in each motor driver file updates encoder position, turn count and speed.
6. User code calls `motor_set_rounds()`, `motor_set_speed()` or `motor_set_current()` in `motor_driver.cpp`. The base class flips the sign if `reverse` is 1, then calls the motor type's `..._forward()` override.
7. In the motor driver files, the position PID output feeds the speed PID, and its output becomes a current or torque command from -1 to 1. That is scaled and written into a static CAN buffer. The math is in `User_Driver/pid_driver.cpp`.
8. `DJI_motor_service`, `LK_motor_service`, `DM_motor_service` and `HT_motor_service`, each in its driver file, queue the buffers of all enabled motors every 1 ms.
9. `can1_sending_service` and `can2_sending_service` in `BSP/CAN_bsp.cpp` take a semaphore count, read the queue and call `HAL_CAN_AddTxMessage`. The transmit-complete interrupt gives the count back.
10. `Task/can_test_task.cpp` is a board-to-board example on `CAN2`: it receives `0x311` (supercapacitor) and `0x305` (chassis yaw) and sends `0x301` every 1 ms. `Task/led_task.cpp` toggles the green LED every 200 ms.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/README.md) | Chinese overview: the three main folders and why the base class handles motor direction |
| [`Task/motor_test_task.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/Task/motor_test_task.cpp) | Start here: how to create and command each motor type |
| [`User_Driver/Motor_Driver/motor_driver.h`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/motor_driver.h) | Base class `motor_dev`: the shared calls every motor type has |
| [`User_Driver/Motor_Driver/motor_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/motor_driver.cpp) | Direction handling, then the call into the motor type's own function |
| [`BSP/CAN_bsp.h`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/BSP/CAN_bsp.h) | Classes `can_device_receive` and `can_device_transmit` |
| [`BSP/CAN_bsp.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/BSP/CAN_bsp.cpp) | Filter setup, send tasks, receive interrupts and callbacks |
| [`Task/can_test_task.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/Task/can_test_task.cpp) | Example of custom CAN messages; packed message structs are in `can_test_task.h` |
| [`User_Driver/pid_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/pid_driver.cpp) | Class `pid`: output limit, integral limit, `pid_calculate`, `pid_reset` |
| [`User_Driver/Motor_Driver/DJI_motor_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/DJI_motor_driver.cpp) | M3508, M2006 and GM6020: ID mapping, turn counting, shared four-motor frames; limits are in the `.h` |
| [`User_Driver/Motor_Driver/DM_motor_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/DM_motor_driver.cpp) | DAMIAO J4310: MIT frame packing, enable, disable, save zero, clear error |
| [`User_Driver/Motor_Driver/HT_motor_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/HT_motor_driver.cpp) | Haitai HT-8115-J9: near copy of the DAMIAO driver, and depends on it |
| [`User_Driver/Motor_Driver/LK_motor_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/LK_motor_driver.cpp) | LK MS5010 and MS6015: single-motor control plus unfinished multi-motor and onboard PID modes |
| [`User_Driver/Motor_Driver/pwm_motor_driver.cpp`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/User_Driver/Motor_Driver/pwm_motor_driver.cpp) | PWM ESC driver (a comment names the Snail motor): speed only, one direction |
| [`Core/Src/freertos.c`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/Core/Src/freertos.c) | All tasks, stack sizes, priorities, queues and semaphores |
| [`Core/Src/can.c`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/Core/Src/can.c) | CAN bit timing, pins (`CAN1` PD0/PD1, `CAN2` PB5/PB6) and interrupt priorities |
| [`underlying_driver.ioc`](https://github.com/Tessia-Gabriel/underlying_driver/blob/a5ab26726d4fa0669496d2b7eec311f58a6513e8/underlying_driver.ioc) | STM32CubeMX project, for changing pins and peripherals |

## To run it on your robot

- Motors: replace the test object in `Task/motor_test_task.cpp` with your own bus, ID, type and direction. Create motors inside a task, since constructors call `osDelay`, and keep them `static` or in a task that never returns.
- DJI IDs (`DJI_motor_driver.cpp`): M3508 and M2006 report on `0x200`+ID, GM6020 on `0x204`+ID. GM6020 IDs 1 to 4 therefore clash with M3508/M2006 IDs 5 to 8 on one bus. The header advises GM6020 IDs 5, 6 and 7.
- DM and HT motors: give each motor on a bus its own `rx_id`. The default is `0x000` for all, and motors that share an ID cannot be told apart. Driver comments say CAN needs a 5 V supply and that motors reply only when sent a frame.
- Motor ranges must match the motor's own settings: `DM_J4310_2EC_P_MAX` 12.5 rad, `V_MAX` 30 rad/s, `T_MAX` 10; `HT_8115_J9` 95.5 rad, 45 rad/s, 18. They are constants in `DM_motor_driver.h` and `HT_motor_driver.h`.
- Gear ratios: there are none in the code. `motor_set_rounds()` counts turns of the motor's own feedback (rotor turns for DJI), so convert to output shaft turns yourself.
- Gains: defaults are in each motor constructor; change the public `velPid` and `posPid`. Order: max output, integral limit, kp, ki, kd. No time step, so gains depend on the 1 ms loop. DJI and LK defaults cap current at 50% and position-move speed at 20%.
- Speed units: `motor_set_speed()` takes a fraction of maximum speed. `motor_get_speed()` returns rpm for DJI, degrees per second for LK, and -1 to 1 for DM and HT, although the comments say rpm.
- Board links: change IDs `0x311`, `0x305`, `0x301` and the structs in `Task/can_test_task.*`. In `SuperCapState`, `FULL` is 0 and `EMPTY` is 2, but the comment beside it says the opposite. Check your supercapacitor board.

## Worth reusing

- `BSP/CAN_bsp.*`: register a CAN ID with a callback, up to 56 per bus. Needs STM32 HAL, CMSIS-RTOS2, and the queues and semaphores from `freertos.c`.
- `User_Driver/pid_driver.*`: small PID class with output and integral limits. To use it elsewhere, remove the HAL and RTOS includes and the `__RAM_FUNC` marker.
- `motor_driver.*`: the `motor_dev` base class, a short pattern for one motor interface with direction handled in one place.
- `DJI_motor_driver.*`: M3508, M2006 and GM6020 with turn counting and grouped frames. Needs `CAN_bsp`, `pid_driver`, `motor_driver` and `container_of` from `main.h`.
- `DM_motor_driver.*` and `HT_motor_driver.*`: MIT frame packing. The HT driver needs the DM files for `float_to_uint`, `uint_to_float`, `RAD2ROUND` and the enable arrays.

## Watch out

- The default build enables an HT-8115 on `CAN1` and holds position `rounds_tmp` = 0, with torque commands up to the full 18 range. Secure the motor before flashing.
- CAN motor constructors wait forever if the motor sends no feedback. One unplugged motor stops that task and every motor created after it. There is no timeout or error message.
- No lost-motor or stale-command protection: the service tasks resend the last command every 1 ms, even if the control task stops. `is_lost` is never used, and `is_id_false` is set but never checked.
- `CAN2` has automatic retransmission off, and semaphore counts return only on transmit complete. Three failed frames, easy with `can_test_task` on an empty bus, can stop `CAN2` until reset. Full queues drop frames and callers ignore it.
- Receive interrupts copy data before checking `dev` for null, so an ID `0x000` frame that hits an unused filter slot writes to a bad address. On `CAN2`, `can_modify_id()` can also wipe the saved filter table.
- DM: only `DM_MIT` mode works. The setters zero the position and speed targets, and the 8-bit ID table drops the `0x100` mode offset. For DM and HT, `motor_reset()` does not set a new zero because `offset_round` is unchanged.
- LK: multi-motor commands are never sent, and ID 4 overruns the 8-byte buffer. The commented LK test line turns this mode on by mistake. `mode` never leaves `torque_ctrl`, so onboard PID is unused. The author notes a small problem in the position loop.
- No license is stated for the project, so ask the author before you copy code into a public repository.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
