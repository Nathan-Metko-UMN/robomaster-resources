# Training log: M3508 speed and position PID on the C board with a DR16 remote

<!-- source: https://github.com/zangqingf1/c-board-m3508-pid-dr16 -->
<!-- section: embedded/tutorials -->
<!-- about: Short trainee log on M3508 speed and position control with the C board, DR16 remote and VOFA plots. -->

A 9-page homework log (fifth assignment, dated 2026-11-29) by a trainee whose team is not stated. It covers driving one M3508 motor from the RoboMaster C board, with DR16 remote input and VOFA plotting. It accompanies a GitHub code repository.

[Chinese PDF](https://raw.githubusercontent.com/zangqingf1/c-board-m3508-pid-dr16/main/%E7%AC%AC%E4%BA%94%E6%AC%A1%E4%BD%9C%E4%B8%9A%20%E6%8A%80%E6%9C%AF%E6%97%A5%E5%BF%97.pdf) · [Repo](https://github.com/zangqingf1/c-board-m3508-pid-dr16) · 9 pages · 2027

## Key points

- CubeMX setup uses four peripherals: CAN1 at 1 Mbps with the RX0 interrupt for the motor, USART3 for the DR16 receiver, USART1 at 115200 8N1 for VOFA, and TIM6 as a 1 kHz control tick.
- The log lists the remote-control serial port as 1M baud with 8 data bits, even parity and 1 stop bit. DJI's DBUS normally runs at 100 kbps, so check the baud rate before copying it.
- Code is split into small files: CAN driver, motor feedback parsing, PID, remote decoding, control modes and VOFA output. This is a readable layout for a first motor project.
- Output shaft angle and speed come from dividing rotor values by the M3508 gearbox ratio, 3591/187 or about 19.2. The encoder scale used is 8191 counts per turn.
- Position mode is a cascade: the angle loop outputs a shaft speed, which is multiplied by the gear ratio and passed to the rotor speed loop, which outputs current.
- A current ramp limits the command change to 800 raw units per millisecond, to prevent large jumps in the current sent to the motor.
- In speed mode the left switch selects forward (up), reverse (middle) or stop (down). In position mode the same switch picks an angle offset from the zero position.
- Five values are streamed to VOFA for tuning: actual and target speed, actual and target angle, and commanded current.
- Tuning advice is brief: raise the integral gain if the speed loop keeps a large steady-state error, and adjust the derivative gain if it oscillates.
- The one specific fault reported is no VOFA output at all. The port labels on the board's cover did not match the actual ports, so the author says to check the manual. The other advice is to use the debugger often.

## Where to look

| Pages | Topic |
|---|---|
| 1 | CubeMX peripheral settings and start of the file list |
| 2-3 | CAN motor messages, gear ratio conversion and PID code |
| 4 | DR16 stick and switch decoding |
| 5-6 | Current ramp, speed mode, position mode and VOFA channels |
| 7-8 | PID tuning for the speed and position loops |
| 9 | Problems met and debugging advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
