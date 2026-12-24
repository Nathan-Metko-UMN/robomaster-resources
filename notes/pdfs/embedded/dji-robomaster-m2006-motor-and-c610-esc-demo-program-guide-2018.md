# DJI RoboMaster M2006 motor and C610 ESC: demo program guide (2018)

<!-- source: https://bbs.robomaster.com/article/7083 -->
<!-- section: embedded/drivers -->
<!-- about: DJI's 2018 guide to driving the M2006 motor and C610 ESC from an STM32F427 board, with CAN setup, message format and demo use. -->

DJI's official 2018 guide to the example program that spins an M2006 gear motor through a C610 ESC from the STM32F427 RoboMaster development board. It covers wiring, flashing, STM32CubeMX CAN setup and the CAN message format. The board and tool versions are old; the motor protocol is the lasting part.

[Chinese PDF](https://rm-static.djicdn.com/tem/RoboMaster%20M2006%20%E5%8A%A8%E5%8A%9B%E7%B3%BB%E7%BB%9F%20DEMO%20%E7%A4%BA%E4%BE%8B%E7%A8%8B%E5%BA%8F.pdf) · [Forum post](https://bbs.robomaster.com/article/7083) · 16 pages · DJI RoboMaster (official) · 2018

## Key points

- CAN runs at 1 Mbps. In CubeMX, check that the time for one bit reads 1000 ns, enable Automatic Bus-Off Management and turn on the CAN receive interrupt.
- The board uses a 12 MHz external crystal, so the HSE input must be set to 12 MHz or the clock tree and CAN timing will be wrong. CAN1 is on PD0 (RX) and PD1 (TX).
- Feedback: each C610 sends a standard 8-byte frame with ID 0x200 + ESC ID, at 1 kHz by default. Bytes 0-1 are rotor angle, 2-3 rotor speed, 4-5 actual output torque, all high byte first; bytes 6-7 are unused.
- Commands: one 8-byte standard frame carries current setpoints for four ESCs, two bytes each, high byte first. ID 0x200 serves ESCs 1-4 and 0x1FF serves ESCs 5-8. ESC 2, for example, reads bytes 2-3.
- The guide contradicts itself on bus size: the text says up to 4 ESCs per CAN bus, but the command table addresses IDs 1 to 8. Check the C610 manual before planning a bus.
- CubeMX does not generate the CAN hardware filter setup. You must write it yourself, and CAN will not work if it is missing or wrong; see my_can_filter_init_recv_all in bsp_can.c.
- With the old HAL used here, reception starts with HAL_CAN_Receive_IT and is handled in HAL_CAN_RxCpltCallback. Re-enable the CAN interrupt before returning, or only one frame arrives.
- After regenerating the project in CubeMX, the serial interrupt handler USART1_IRQHandler must be edited by hand again, or the DR16 receiver may stop working.
- The demo closes a PID speed loop and takes its target from the user button, a DR16 receiver or a hobby PWM receiver (1-2 ms pulses). Connect only one receiver; either one disables the button.
- Quick diagnosis: a blinking green LED means the ESC link is good; green off or constantly on means a CAN connection fault. A slow red blink appears when a DR16 is connected.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Parts list, tools and board connectors |
| 4-7 | Flashing the demo with J-Link and J-Flash |
| 7-9 | Running the demo by button, DR16 or PWM receiver |
| 9-12 | CubeMX install, clock, CAN and interrupt settings |
| 12 | Program flowchart and the USART1 warning |
| 13 | ESC feedback frame, CAN filter and receive code |
| 14 | Current command frames and PID diagram |
| 15 | Links to the C610, M2006, board and HAL manuals |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
