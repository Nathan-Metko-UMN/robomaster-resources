# BIT DreamChaser RM2025: balancing infantry chassis controller board, schematic, layout and BOM

<!-- source: https://bbs.robomaster.com/article/713174 -->
<!-- section: electrical/main-boards -->
<!-- about: Schematics, PCB view and parts list of an STM32G473 board with BMI088, three CAN buses and a separate 5 V output for a balancing infantry chassis. -->

Printout of the open-source chassis main controller board for a balancing infantry, from the DreamChaser team of Beijing Institute of Technology, RM2025. It holds three schematic sheets (title blocks dated 4/02/2025), one PCB layout view and a parts list, with no explanatory text or test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/1a48e7b495d94b8aaf105bf95c75acbf1743583244544/ChassisBalance.pdf) · [Forum post](https://bbs.robomaster.com/article/713174) · 5 pages · DreamChaser, Beijing Institute of Technology · 2025

## Key points

- The main controller is an STM32G473CBT6 in LQFP-48 with a 12 MHz crystal, a reset button and an SWD port. This small chip gives the board three separate FDCAN buses.
- Each CAN bus has its own SN65HVD1050DR transceiver, three vertical GH1.25 2-pin sockets in parallel and a fixed 120 ohm resistor. That makes nine CAN sockets, so motors can plug in without a separate CAN hub.
- The 120 ohm terminators have no jumper. A CAN bus should have one at each end, two in total. If the motors or other boards on a bus already provide both, remove that bus's resistor (R7 for FDCAN1, R9 for FDCAN2, R8 for FDCAN3).
- A BMI088 IMU sits on the board over SPI, with separate chip selects for accelerometer and gyro. The layout cuts two bracket-shaped slots through the PCB around it, which looks meant to isolate it from board stress and heat.
- Board power: XT30 input to an MP9943 buck converter (22 uH inductor rated 3 A) for 5 V, then an LM1117 linear regulator for 3.3 V. A 10 uH inductor and capacitors filter a separate 3.3 V analog supply for the MCU.
- A second buck converter, an MPQ4317 with a 10 uH inductor, makes an independent 5 V output for external devices. It goes to a USB-A socket (power only, data pins unconnected) and a vertical XT30.
- Other ports: three GH1.25 4-pin UART sockets that also supply 5 V, and one micro-USB socket wired to the MCU's USB pins. USB 5 V joins the board's 5 V rail through a 0 ohm resistor (R19).
- Check the UART labels before wiring. In the schematic, socket UART3 carries the UART1 signals, socket UART1 carries UART2, and socket UART2 carries UART3.
- Our review notes: there is no fuse, reverse-polarity protection or surge clamp on the power input. The transceivers' VREF pins are tied to 3.3 V. FDCAN1 receive shares the BOOT0 pin (10 kohm pull-down), and an idle CAN line holds it high, so check the MCU's boot option bytes. Compare all with the datasheets before copying.
- For hand assembly, note that nearly all small resistors and capacitors are 0402, and both buck converters are QFN packages (3x3 mm and 4x4 mm).

## Where to look

| Pages | Topic |
|---|---|
| 1 | Board power: 5 V buck converter, 3.3 V regulator, analog filter, power LED |
| 2 | MCU pinout, BMI088, three CAN buses, UART, SWD and USB |
| 3 | Separate 5 V output converter for external devices |
| 4 | PCB layout with part positions and IMU slots |
| 5 | Parts list with values, footprints and quantities |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
