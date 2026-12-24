# CKYF2305Driver user guide: UART speed-controlled friction wheel motor driver (March 2021)

<!-- source: https://bbs.robomaster.com/article/8032 -->
<!-- section: electrical/motor-drivers -->
<!-- about: Short guide to a 6S, 10 A friction wheel ESC with closed-loop speed control: settings mode, PID tuning, UART frame format and sample C code. -->

A 4-page user guide for the CKYF2305Driver, an ESC that holds a friction wheel motor at a set speed. It came with a March 2021 forum post on constant-speed friction wheel motors; the team is not stated. It covers setup, PID tuning and the serial speed command, not the circuit or test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202103/24/133333ijt3whc0ht6wxvt3.attach/CKYF2305Driver%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/article/8032) · 4 pages · 2021

## Key points

- Power: 6S battery supply, 10 A maximum current, with a fuse for protection.
- Status light: green is normal running, blue is settings mode, and red means either stall protection has tripped or settings have just been saved.
- To enter settings mode, connect the ESC to a PC through a USB-to-serial adapter at 115200 baud, then hold its button while powering it on. In this mode it also streams motor speed to the PC while turning, so you can plot the response.
- Tuning uses the flight-controller settings page of the ANO (Niming) ground station PC program. The PID11 slot holds the speed loop gains (uint16), and the P field of PID12 holds the ESC ID (uint8).
- After tuning, short-press the ESC button and check that the light turns red. Skip this and the new gains and ID are lost at power-off.
- Speed command is 8 bytes over UART: 0xAA, 0xAF, 0xE0, 0x03, ESC ID, speed high byte, speed low byte, checksum. Speed is a signed 16-bit value in rpm; the checksum is the low 8 bits of the sum of the first seven bytes.
- Worked example to test your code: ID 1 at 5000 rpm (0x1388) gives data bytes 0x13 and 0x88 and checksum 0xD8.
- The ESC ramps up gradually to limit inrush current, so firmware must wait after setting a speed before the wheels reach it. The guide gives no ramp time.
- Page 4 has a short C function for STM32 HAL that builds the frame and sends it by UART DMA. Its buffer is a local variable, so make it static or global before reuse: DMA may still be reading it after the function returns.
- Small error on page 3: it says a sum of 258 overflows to 3, but the correct 8-bit result is 2. The full worked example and the code are correct.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Power limits, light meanings, baud rate, entering settings mode, PID and ID slots |
| 2 | Saving settings and the speed command frame layout |
| 3 | Worked example for 5000 rpm, including the checksum |
| 4 | Sample C function for sending a speed command |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
