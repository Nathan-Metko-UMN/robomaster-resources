# CAN bus: common problems

CAN wiring, termination, bus load, IDs, bit timing and FDCAN for DJI motors on STM32 boards. First check that the bus has exactly two 120 ohm terminators (about 60 ohm in total) and fewer than 8 motors.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Termination and wiring](#termination-and-wiring) · [Too many motors on one bus](#too-many-motors-on-one-bus) · [IDs and command frames](#ids-and-command-frames) · [No CAN communication](#no-can-communication) · [Clock and bit timing](#clock-and-bit-timing) · [FDCAN on STM32H7](#fdcan-on-stm32h7) · [Match faults and board links](#match-faults-and-board-links)

## Termination and wiring

**CAN fails when several DJI motors or ESCs share one bus. How do I set the termination resistors?**  
Use exactly two 120 ohm resistors, one at each end of the bus, for about 60 ohm in total. More in parallel pull the resistance too low. DJI motors and ESCs have a switch for theirs. If the main board has one built in, leave only one ESC switched on. One team got 8 C620s back by switching 4 to OFF. Also check that no resistor has fallen off. On custom boards, desolder extra ones. <sub>tested; 2015 to 2023 · threads [1](https://bbs.robomaster.com/article/5594), [2](https://bbs.robomaster.com/article/8910), [3](https://bbs.robomaster.com/article/8350), [4](https://bbs.robomaster.com/article/4074)</sub>

**How should CAN nodes be chained, and how long can a branch be?**  
Wire a daisy chain from node to node, with 120 ohm at the first and last node. Keep each branch within about 0.3 m at 1 Mbps, because branches cause signal reflections. A star can work if all branches have equal length: put N x 60 ohm at the end of each of the N branches (180 ohm for 3) and none at the center. If lengths differ, use a CAN hub. <sub>2015 · thread [1](https://bbs.robomaster.com/article/1644)</sub>

**What cable should I use for CAN, or to extend a CAN cable that is too short?**  
Use twisted pair with about 120 ohm characteristic impedance, shielded for long runs or strong electrical noise. Choose thicker wire for longer runs, because high DC resistance weakens the signal at the far node. For a short extension, use silicone-insulated wire or a longer proper CAN cable. Jumper (Dupont) wires are for bench tests only, not matches. <sub>2015 to 2022 · threads [1](https://bbs.robomaster.com/article/9033), [2](https://bbs.robomaster.com/article/1644)</sub>

## Too many motors on one bus

**Eight motors on one CAN bus lose control, but any seven work. How many can one bus carry?**  
Plan for 6 or 7 at most and move the rest to CAN2. At 1 Mbps the bus carries about 125 bytes per ms. Each DJI motor sends a frame of about 14 bytes at 1 kHz, so 8 motors use 112 bytes and leave 13, less than one command frame. Eight is the theoretical limit, but many teams lost feedback or control there. Teams report running more than ten motors reliably over two buses. <sub>tested; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/8935), [2](https://bbs.robomaster.com/article/8281), [3](https://bbs.robomaster.com/article/7914), [4](https://bbs.robomaster.com/article/7367)</sub>

**Motor feedback works when I turn the motor by hand, but stops as soon as I send current commands. Why?**  
The send call is probably in while(1) without a delay, so the board floods the bus and motor feedback cannot get through. Send at a fixed period from a timer interrupt or a periodic task. One reply suggests one frame every 2 ms. If it still fails, check the CAN configuration and the receive interrupt. <sub>tested, staff; 2015 to 2021 · threads [1](https://bbs.robomaster.com/article/7180), [2](https://bbs.robomaster.com/article/536)</sub>

**How can I reduce CAN load on a robot with many motors and a supercapacitor controller?**  
Split motors over CAN1 and CAN2 and lower the message frequency where you can. One reply says industrial practice keeps bus load below 70%; a CAN analyzer shows the real load. One hero team let the supercapacitor controller run the chassis motor loop itself, so chassis motor traffic stayed off the main bus. <sub>tested, staff; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8415), [2](https://bbs.robomaster.com/article/7367), [3](https://bbs.robomaster.com/article/7426), [4](https://bbs.robomaster.com/article/5782)</sub>

## IDs and command frames

**I send on 0x200 and only ever read 0x200 back. Which ID carries the C620 feedback?**  
Read feedback from 0x200 + ESC ID, so ESC 1 is 0x201. 0x200 is the command frame you send, not feedback. Each ESC replies in its own frame with speed, current and temperature. If you only see 0x200 with your own command in it, check the CAN init and mode in your code. Once its ID is set, the ESC needs no init command after power-on. <sub>tested; 2018 · threads [1](https://bbs.robomaster.com/article/4118), [2](https://bbs.robomaster.com/article/3939)</sub>

**My M3508 or M2006 does not spin when I send frames with ID 0x200. How is the command built?**  
Put a 16-bit current value for each motor in the frame, high byte then low byte. The 8 data bytes hold 2 bytes for each of 4 motors, and each ESC takes only its own 2. More than 4 motors need a second command frame, 0x1FF for IDs 0x205 to 0x208. Do not fill the bytes with arbitrary values. If it still fails, step through the official example in the debugger. <sub>tested; 2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7626), [2](https://bbs.robomaster.com/article/5934), [3](https://bbs.robomaster.com/article/6431), [4](https://bbs.robomaster.com/article/3939)</sub>

**Motors clash or the wrong motor moves after I add or replace one. How should I assign IDs?**  
Give every motor on one bus its own ID; the controller tells motors apart only by ID. IDs must be unique only within one bus, so motors on CAN1 and CAN2 can share the same ID. If two groups conflict, move one, such as the friction wheels, to the other bus. If they still clash there, adapt the code to the new motor layout. <sub>2015 to 2021 · threads [1](https://bbs.robomaster.com/article/8640), [2](https://bbs.robomaster.com/article/5734), [3](https://bbs.robomaster.com/article/721)</sub>

**Commanding one motor makes another twitch, or motors jitter when I add more. What should I check?**  
Check in this order: 1) termination, about 60 ohm in total; 2) the number of motors on the bus, since 8 fills it; 3) the send code, for currents mixed up between motors or frames; 4) PID tuning. These are the causes suggested in several threads; not every team confirmed which one it was. <sub>2020 to 2022 · threads [1](https://bbs.robomaster.com/article/8910), [2](https://bbs.robomaster.com/article/7869), [3](https://bbs.robomaster.com/article/7426), [4](https://bbs.robomaster.com/article/4074)</sub>

**Two CAN nodes send at the same time. Which message wins, and how should I choose IDs?**  
The lower ID wins, so give your most important messages the lowest IDs. Nodes compare IDs bit by bit, and a 0 (dominant) overrides a 1 (recessive). The winning frame is not damaged; the losers stop and wait for a free bus. The ID sets priority and is not a destination address. <sub>2015 to 2018 · threads [1](https://bbs.robomaster.com/article/4987), [2](https://bbs.robomaster.com/article/377)</sub>

## No CAN communication

**A CAN motor does not respond. How do I tell a code fault from a wiring or hardware fault?**  
1) In the debugger, compare bit rate, transmit and receive registers, ID type (standard or extended) and data bytes with what you intended. 2) Put a scope or logic analyzer on the MCU's CAN pins to see if frames leave and at what bit rate. 3) Use a CAN analyzer on the bus to separate transmit from receive faults. A waveform alone does not prove that the bit rate or ID is right. <sub>tested; 2015 to 2019 · threads [1](https://bbs.robomaster.com/article/5594), [2](https://bbs.robomaster.com/article/648), [3](https://bbs.robomaster.com/article/441)</sub>

**CAN works in loopback mode but not on the real bus. What should I check?**  
First make sure the init code is set to normal mode, not loopback. Then check the transceiver: one team had a cold solder joint on a TJA1050, and several had counterfeit or dead chips. Loopback does not test the transceiver or the wiring. Compare with a known good board before you redesign. F1 driver settings cannot simply be copied to an F4. <sub>tested; 2015 · threads [1](https://bbs.robomaster.com/article/573), [2](https://bbs.robomaster.com/article/736), [3](https://bbs.robomaster.com/article/776), [4](https://bbs.robomaster.com/article/448)</sub>

**Can I connect a motor's CANH and CANL directly to STM32 pins such as PA11 and PA12?**  
No. Those pins are logic-level CAN RX and TX, so you need a CAN transceiver such as the TJA1050. Connect PA11/PA12 to its RXD/TXD, and its CANH/CANL to the motor's CAN port. Configure the pins as CAN, not UART, and power the motor separately. If there is still no response, check for swapped wires. <sub>2018 · threads [1](https://bbs.robomaster.com/article/4201), [2](https://bbs.robomaster.com/article/4012)</sub>

## Clock and bit timing

**The program runs but CAN is dead or shows stuff errors on my own or a different STM32 board. Why?**  
Check the crystal frequency in the project first. Examples often assume 25 MHz, while the board may have 8 MHz or another value; then the system clock and CAN bit rate are both wrong. Set the real crystal value and correct the PLL. A UART running at the wrong speed is a clue. Two boards with the same error can still talk to each other, so measure on a scope: one bit must last 1 us. <sub>tested; 2015 to 2017 · threads [1](https://bbs.robomaster.com/article/3832), [2](https://bbs.robomaster.com/article/3107), [3](https://bbs.robomaster.com/article/2368), [4](https://bbs.robomaster.com/article/648)</sub>

**What CAN bit rate, timing and sample point do DJI ESCs need?**  
Set 1 Mbps; the 1 kHz in the manuals is the feedback rate. A working CubeMX setting for a 25 MHz crystal and 168 MHz sysclk is prescaler 3, BS1 9, BS2 4, SJW 1, with the sample point at about 71.4%. No official DJI sample point was found. If CubeMX rejects the values from the official example (reported above version 5.3.0), generate the project and edit the timing in the code. <sub>2015 to 2021 · threads [1](https://bbs.robomaster.com/article/8585), [2](https://bbs.robomaster.com/article/8582), [3](https://bbs.robomaster.com/article/8034), [4](https://bbs.robomaster.com/article/504)</sub>

## FDCAN on STM32H7

**On an STM32H7 with FDCAN in classic mode, the receive interrupt fires but no data arrives. Why?**  
Set DataLength in the FDCAN TxHeader to FDCAN_DLC_BYTES_8, not to plain 8. In the library version used, the constant is 0x00080000U, and the change fixed the fault. Another user said plain 8 worked in their setup, so the named constant is the safer choice. <sub>tested; 2024 · thread [1](https://bbs.robomaster.com/article/18270)</sub>

**How do I set up classic CAN in CubeMX on the DM-MC02 board (STM32H723VGT6)?**  
Set HSE to Crystal/Ceramic Resonator with 24 MHz input, use HSE as PLL source, set the core clock to 480 MHz and activate FDCAN1. Set CORTEX-M7 Speculation default mode to Disabled, and leave MPU and cache off at first. With FreeRTOS, move the SYS timebase from SysTick to TIM2. The board has three FDCAN ports; this setup drove four DM-J4310 motors. <sub>2024 · thread [1](https://bbs.robomaster.com/article/18270)</sub>

## Match faults and board links

**Motors stop or run wild after the robot hits a wall or another robot, but never in testing. What helps?**  
Enable automatic bus-off recovery so that CAN comes back by itself. HAL: hcan1.Init.AutoBusOff = ENABLE; Standard library: CAN_ABOM = ENABLE. The team suspected static or shorts that corrupt data or force bus-off, but did not prove it. This setting does not prevent the fault, so also design static protection into the frame and boards. <sub>2021 · thread [1](https://bbs.robomaster.com/article/8217)</sub>

**How should two type C boards, for example gimbal and chassis, talk to each other?**  
Use CAN for small amounts of data; one reply suggests a UART link for larger amounts. A simple protocol of your own with the 11-bit ID and 8 data bytes is enough. CANopen adds PDO, SDO and NMT messages that a robot with few devices does not need. Example code: https://gitee.com/hnuyuelurm/basic_framework <sub>2018 to 2023 · threads [1](https://bbs.robomaster.com/article/9392), [2](https://bbs.robomaster.com/article/5049)</sub>

**How can we isolate CAN between the hero chassis and the modular 42 mm shooter for the 2027 rules?**  
One open-source repeater based on TI TIDA-01487 worked on a robot with about 140 ns delay: TCAN1042 on one side, NSI1042 on the isolated side, URB2412YMD-20WR3 isolated supply, no MCU. Never join the two grounds, not even through a debug cable. The non-isolated side has a fixed 120 ohm terminator, the isolated side a switchable one. The rule S145 short-circuit and wrong-supply tests were still open in 2026. <sub>tested; 2026 · thread [1](https://bbs.robomaster.com/article/2256871)</sub>
