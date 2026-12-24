# Controller boards: common problems

Flashing, power, pinout and repair of RoboMaster type A and C boards, the DM-MC02 and custom STM32 boards. First check that the board has its own power and that every connector matches the pin order in the board manual.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Board will not flash](#board-will-not-flash) · [Wrong behavior after flashing](#wrong-behavior-after-flashing) · [No power on outputs](#no-power-on-outputs) · [Burnt boards](#burnt-boards) · [Connectors and ports](#connectors-and-ports) · [Example code and board choice](#example-code-and-board-choice) · [Custom boards](#custom-boards)

## Board will not flash

**How do I flash a type A or type C development board?**  
Use SWD with a J-Link or ST-Link: connect VCC, GND, SWCLK and SWDIO, and install the debugger driver first. The type C USB port does not show up as a serial port; it can flash only in DFU mode, after you change the boot configuration. Type A can also be flashed over serial port 1 after changing the BOOT0 level. The type A manual is unclear on this, so read the type C getting-started manual. <sub>staff; 2017 to 2025 · threads [1](https://bbs.robomaster.com/article/557396), [2](https://bbs.robomaster.com/article/440992), [3](https://bbs.robomaster.com/article/8815), [4](https://bbs.robomaster.com/article/6909)</sub>

**J-Link or ST-Link finds no target, or the SWD download fails. What should I check?**  
Check in this order: 1) SWD wire order, pin by pin. 2) The board has its own power supply. 3) The cable is 25 cm or shorter; cutting it fixed an "invalid ROM table" error for one team. 4) Keil is set to SWD, not JTAG, with a lower clock; one old board needed 500 kHz or less. 5) Try another PC. If that works, check the J-Link driver and Keil setup on yours. <sub>tested; 2015 to 2018 · threads [1](https://bbs.robomaster.com/article/4202), [2](https://bbs.robomaster.com/article/5050), [3](https://bbs.robomaster.com/article/3009), [4](https://bbs.robomaster.com/article/363)</sub>

**The board refuses every download after I flashed a bad program. How do I recover it?**  
Short NRST to GND, start the download, then release. On the 2017 STM32F427 board NRST is at capacitor C57 on the back; batches differ, so check your schematic. Or pull BOOT0 high, connect and erase the full chip, or flash over serial on PA9 (TX) and PA10 (RX). The usual cause is a wrong crystal or PLL setting that overclocks the chip, so correct the clock before you flash again. <sub>tested; 2016 to 2019 · threads [1](https://bbs.robomaster.com/article/5532), [2](https://bbs.robomaster.com/article/3128), [3](https://bbs.robomaster.com/article/3074), [4](https://bbs.robomaster.com/article/2466)</sub>

**Our STM32H7 stopped running and flashing after we set PWR_EXTERNAL_SOURCE_SUPPLY. Can we recover it?**  
Sometimes. Hold the board in reset, click download, then release reset; it may take several tries. Flash firmware whose supply setting matches your hardware. The chip cannot run when external core supply is set in firmware but the board does not feed the right voltage to the VCAP pins. <sub>2025 · thread [1](https://bbs.robomaster.com/article/714071)</sub>

**The download succeeds, but the new program does not start until I power-cycle the board. Why?**  
Tick Reset and Run in Keil's flash download settings. Without it, the new program does not start by itself after an SWD download. If it still does not run, check that the crystal frequency in the project matches the board. <sub>tested; 2016 to 2017 · threads [1](https://bbs.robomaster.com/article/3871), [2](https://bbs.robomaster.com/article/3074), [3](https://bbs.robomaster.com/article/2466)</sub>

**The 4-pin SWD plug keeps coming loose on the robot. What can we use instead?**  
Fix a small probe to the robot. HKUST published a 20x12x5 mm J-Link OB with USB-C, about 15 RMB each in a batch: github.com/hkustenterprize/RM2025-Tiny-JLink. Another team used a micro USB socket as the SWD connector on its own boards. If you do that, label it clearly: plugging that port into a computer burns the board. <sub>tested; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/760967), [2](https://bbs.robomaster.com/article/5540)</sub>

**How can teammates without Keil or CLion flash the robot?**  
Give them the compiled file and one of these: STM32CubeProgrammer on a PC, an offline programmer, or a phone app that flashes through USB DFU or a connected ST-Link. One team packaged arm-eabi-gcc and OpenOCD with a Python flashing program so that another campus could also change the code: backen/ccut_-robot_-v2.0 on Gitee. <sub>2025 · thread [1](https://bbs.robomaster.com/article/425784)</sub>

## Wrong behavior after flashing

**The type C board beeps nonstop and its LED cycles red, green and blue after flashing. Is it broken?**  
Probably not. The official program checks its devices and beeps while an expected motor or peripheral is missing. Connect everything and check the wiring. For bench tests, disable the buzzer code, not the safety detect task. If the beeping starts only when you turn on the remote, check the gimbal motors, pitch first. One user had the same symptom from a hard fault in the code. <sub>tested; 2021 to 2022 · threads [1](https://bbs.robomaster.com/article/8702), [2](https://bbs.robomaster.com/article/8030), [3](https://bbs.robomaster.com/article/7955)</sub>

**UART data is garbage, and CAN, PWM or D-BUS fail, although the code flashes fine. Why?**  
Set HSE to the crystal that is really on your board, then rebuild. A wrong value shifts every baud rate and timer. The type B board has 12 MHz, the official 2015-2016 boards 25 MHz, and many custom boards 8 MHz. If the schematic does not show the value, look in the parts list. For 8 MHz in older code, set PLL_M to 8 and HSE_VALUE to 8000000. <sub>tested; 2015 to 2019 · threads [1](https://bbs.robomaster.com/article/6281), [2](https://bbs.robomaster.com/article/2593), [3](https://bbs.robomaster.com/article/200), [4](https://bbs.robomaster.com/article/461)</sub>

**UART output is clean with the ST-Link plugged in but garbage with only a USB-to-TTL adapter. Why?**  
Power the board from a 6S battery on its power input while you debug. This was seen on a type B board: the ST-Link feeds 3.3 V straight to the chip, but the USB-to-TTL adapter alone leaves the MCU undervolted. The code was not at fault. <sub>tested; 2019 · thread [1](https://bbs.robomaster.com/article/6846)</sub>

**The startup sound is gone after I flashed my own program. Can I restore the factory firmware?**  
Silence is normal: the sound was part of the factory program, and your firmware replaced it. For type C, a user posted the factory binary in 2022: https://rm-static.djicdn.com/tem/35228/user_program.bin. For type A, nobody in the threads found a copy of the factory test program, so back it up before the first flash. <sub>tested; 2018 to 2022 · threads [1](https://bbs.robomaster.com/article/9126), [2](https://bbs.robomaster.com/article/7519), [3](https://bbs.robomaster.com/article/6527), [4](https://bbs.robomaster.com/article/4816)</sub>

**With the official infantry code, the chassis stops responding when a gimbal motor is offline. Why?**  
It is a safety feature. If a gimbal motor fails at startup, the chassis code assumes that the gimbal has not started and stays in protection. Fix the motor or its wiring first. Do not comment out the detect task to get around it: the remote then cannot stop a runaway motor, and you must cut the power. The 2020 code reports faults by OLED, buzzer and USB serial. <sub>staff; 2020 · thread [1](https://bbs.robomaster.com/article/6909)</sub>

**On an old official robot, the gimbal hits its stop or the chassis is dead after new firmware. What now?**  
Erase the full chip, flash again, then calibrate gyro and encoders and power-cycle. Official firmware from 2016-2018 does not run the gimbal and chassis properly without calibration data, and old data in flash can spoil a new calibration. The full erase was also advised for 2015 robots, but no team reported back. Also recalibrate the gimbal center after you change a gimbal motor or the control board. <sub>tested; 2015 to 2018; older gear · threads [1](https://bbs.robomaster.com/article/4639), [2](https://bbs.robomaster.com/article/3307), [3](https://bbs.robomaster.com/article/2523), [4](https://bbs.robomaster.com/article/2524)</sub>

## No power on outputs

**The 24 V outputs of the type A board are dead, or only one of four ESCs lights up. Why?**  
Firmware must switch them on. Set PH2, PH3, PH4 and PH5 as push-pull GPIO outputs and drive them high. Mapping: POWER1 = PH3, POWER2 = PH5, POWER3 = PH4, POWER4 = PH2. The M2006 demo enables only one output. If you still measure 0 V, check that the generated code does not write GPIO_PIN_RESET. The 12 V outputs are always on. <sub>tested; 2018 to 2021 · threads [1](https://bbs.robomaster.com/article/8337), [2](https://bbs.robomaster.com/article/7083), [3](https://bbs.robomaster.com/article/4695), [4](https://bbs.robomaster.com/article/5245)</sub>

**A servo on the type A board does not move. What should I check?**  
Check the servo's stall current first. A reply names the board's converter as a TPS54540, 5 A maximum. A 60 kg servo with 3.5-6.2 A stall current did not move, while a 40 kg servo with 2-2.5 A worked. Then check that the supply voltage suits the servo, that the pin is set as a PWM output, and that you change the duty cycle. <sub>2019 · threads [1](https://bbs.robomaster.com/article/5565), [2](https://bbs.robomaster.com/article/5521), [3](https://bbs.robomaster.com/article/5435)</sub>

**Can the board drive a 12 V brushed DC motor in both directions?**  
Not directly. No output can switch between +12 V and -12 V, because the board is made to control brushless motors through ESCs. Add an H-bridge driver and let the board control that. <sub>2018 · thread [1](https://bbs.robomaster.com/article/4216)</sub>

## Burnt boards

**The supply trips when I connect 24 V to the type A board, but it still flashes over SWD. What failed?**  
Probably the TVS diode on the 24 V input. With power off, measure the input and the diode on the back of the board. If it is shorted, replace it with the same type; one team identified it as SMAJ28CA. The board can run without it but then has no surge protection. Before you reconnect, check the ESCs, load wiring, power distribution board and anything conductive under the case. <sub>tested; 2019 to 2024 · threads [1](https://bbs.robomaster.com/article/8419), [2](https://bbs.robomaster.com/article/6003), [3](https://bbs.robomaster.com/article/6129)</sub>

**The board or its TVS diode keeps dying when motors brake or friction wheels stop. How do we prevent it?**  
Add an external diode protection stage at the controller's power input; one team lost no more boards after that. The likely cause is back-EMF from motors as they slow down. Also ramp motors up with a soft start, avoid PID output that makes the current jump, and keep spare TVS diodes. Another team advises powering the board from the referee system output, not straight from the battery. <sub>2018 to 2020 · threads [1](https://bbs.robomaster.com/article/7530), [2](https://bbs.robomaster.com/article/6943), [3](https://bbs.robomaster.com/article/4476)</sub>

**The board died or sparked when I plugged in a module or a second board. How do we avoid this?**  
Compare the pin order of both connectors, power and ground included, and check each wire with a multimeter before the first power-up. A plug that fits can still be wired differently. One team used a straight ribbon cable where a reversed one was needed, which put 24 V on signal lines. Their 3.3 V short came from a dead CAN transceiver, and replacing it fixed the board. <sub>tested, staff; 2015 to 2017 · threads [1](https://bbs.robomaster.com/article/3225), [2](https://bbs.robomaster.com/article/292), [3](https://bbs.robomaster.com/article/277)</sub>

**How should we mount the board so that it does not short out?**  
Use the screw holes with copper or plastic standoffs, and never let the underside rest on metal parts. A 3D-printed case bolted to the robot holds the board more firmly. Screws also make removal easier than glue. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5311)</sub>

## Connectors and ports

**UART3 on the type A board does not work, but the same code works on UART6. Why?**  
Check the cable. RoboMaster staff said that the UART3 connector has a different pin order from the UART6 connector, so a cable made for UART6 is wrong on UART3. Compare each pin with the board manual. UART3 itself works as a normal serial port. <sub>staff; 2019 · thread [1](https://bbs.robomaster.com/article/5867)</sub>

**Which connectors and CAN ports do the type A and type C boards use?**  
Type A: per a forum reply, ports with a latch are GH1.25, ports without a latch PH1.25, and the power input is XT30. Its 2-pin CAN connectors are all CAN1 and the 4-pin ones are CAN2. Type C: the 2-pin and 4-pin CAN connectors are wired in parallel, so use either; a cable from 4-pin to 2-pin also works. Check the pin order before you use a third-party cable. <sub>tested; 2019 to 2020 · threads [1](https://bbs.robomaster.com/article/7630), [2](https://bbs.robomaster.com/article/7083), [3](https://bbs.robomaster.com/article/6470)</sub>

**Can I use the same CAN cables for Damiao and DJI motors on a DM-MC02?**  
No. Damiao motors use a different CAN pin order from DJI motors such as the M3508, so make separate cables and label them. On your own expansion board, use a different connector for 3.3 V and 5 V, for example PH2.0, so that nobody plugs power into a signal port. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1883324)</sub>

**Can the type C board talk to the onboard computer through its USB port?**  
Yes. USB_DP and USB_DM on the port are the USB data lines. Set up the USB peripheral in STM32CubeMX, then read the matching USB port on the computer. The port does nothing as a serial link until your firmware includes the USB code. <sub>staff; 2020 to 2022 · threads [1](https://bbs.robomaster.com/article/8999), [2](https://bbs.robomaster.com/article/6909)</sub>

**The official OLED module (SH1106G) flickers with the official driver. How do I fix it?**  
In oled_set_pos(), change the last line to oled_write_byte((x & 0x0f), OLED_CMD). The official code uses 0xf0 there, which sets the low column address wrongly. One user still saw slight flicker after the change. A 2020 reply says that this module is discontinued. <sub>tested; 2020; older gear · thread [1](https://bbs.robomaster.com/article/7389)</sub>

## Example code and board choice

**Where is example code for each board?**  
On GitHub. Type C: RoboMaster/Development-Board-C-Examples, with the embedded tutorial. Type A: RoboMaster/DevelopmentBoard-Examples, or the beginner project sikaxn/RoboMentors_Board for Keil 5. Type B: users found no official examples. DM-MC02 (STM32H723): GrassFanWang/COD-H7-Template for Keil or GrassFanWang/COD_H7_Template_CLion, which had little testing on robots. <sub>tested, staff; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/434199), [2](https://bbs.robomaster.com/article/557396), [3](https://bbs.robomaster.com/article/440992), [4](https://bbs.robomaster.com/article/55046)</sub>

**Should we use the type C board, a DM-MC02, or our own board?**  
Type C is already very complete; take it if the budget allows and you need no special functions. The DM-MC02 adds a third CAN (FDCAN), one more UART and two RS485 ports. Build your own for lower cost, smaller size or quick replacement. Do not copy the type A board: it has 6 layers and is hard to repair. A 2022 forum reply says any controller is allowed; confirm that in the current build rules. <sub>staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/434199), [2](https://bbs.robomaster.com/article/8844), [3](https://bbs.robomaster.com/article/6909), [4](https://bbs.robomaster.com/article/7497)</sub>

**Is an STM32H723 board much faster than the type C board for IMU attitude calculation?**  
Only with cache on. The same algorithm took 220-230 us on type C (STM32F407, 168 MHz). On the DM-MC02 (480 MHz) it took 200-205 us without cache and 100-105 us with it. With cache you must set up the MPU and handle cache/DMA conflicts. Blocking SPI sensor reads cost far more time than the math, so fix those first. <sub>2024 · thread [1](https://bbs.robomaster.com/article/18269)</sub>

## Custom boards

**What should we check before we order our own STM32 controller board?**  
Fix the function, wire order and package of every connector, and keep peripherals on separate boards so they survive a redesign. Do not use a small-signal MOSFET (200 mA) for reverse-polarity protection; it can burn out. Bring VCC and GND out next to the PWM pins. Check OLED pin order, SWD pull-ups and mechanical clearance. Agree the outline with the mechanical group early. <sub>tested; 2015 to 2023 · threads [1](https://bbs.robomaster.com/article/9106), [2](https://bbs.robomaster.com/article/7497), [3](https://bbs.robomaster.com/article/1412)</sub>

**How do we stop a fault on an external 5 V port from killing the whole board?**  
Give external 5 V outputs their own buck converter and protection, separate from the system 5 V rail. On one H723 board, high voltage probably came in through a UART port's 5 V pin and killed the 3.3 V regulator, CAN chips and MCU. For a servo port, the designers of an open-source H723 board advise an FCCM part such as the MP9943A or LMR51430XF; one reply disagrees. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1659023)</sub>

**Our STM32H723 runs above 60 °C and heats the IMU. How do we cool it?**  
Bypass the internal LDO and feed the core from an external DC-DC, for example a TLV62569A; one developer then measured about 40 °C. For VOS0 supply 1.33-1.4 V, typically 1.38 V. Join all VCAP pins, with 100 nF on each instead of 2.2 uF. Set SupplySource to PWR_EXTERNAL_SOURCE_SUPPLY in CubeMX only if the board has this supply; otherwise the chip will not run or flash normally. <sub>tested; 2025 · thread [1](https://bbs.robomaster.com/article/714071)</sub>

**How do we lay out a PCB so that motor drivers do not disturb the MCU?**  
Split the board into analog, digital and power zones, each with its own supply and ground branch from one common point. Put power drivers at the board edge by their connectors. Fit a decoupling capacitor with short leads at every IC and 100 uF or more at the power input. Keep the crystal close to the MCU with no other signals under it. In ribbon cables, order wires ground-signal-ground. <sub>2015 · threads [1](https://bbs.robomaster.com/article/331), [2](https://bbs.robomaster.com/article/143)</sub>
