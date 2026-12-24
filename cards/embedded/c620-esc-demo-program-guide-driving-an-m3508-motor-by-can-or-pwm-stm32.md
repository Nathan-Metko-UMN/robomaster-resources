# C620 ESC demo program guide: driving an M3508 motor by CAN or PWM (STM32F427)

<!-- source: https://github.com/Mingyang-Sheep/RoboMaster-A-iBUS-M3508-Control -->
<!-- section: embedded/drivers -->
<!-- about: Short guide to a demo that drives an M3508 motor through a C620 ESC by CAN or PWM, with wiring, code layout and power warnings. -->

A 7-page guide to a demo program that runs an M3508 motor through a C620 ESC from the RoboMaster main controller board (STM32F427). The document names no author or season; this copy sits in the GitHub repository Mingyang-Sheep/RoboMaster-A-iBUS-M3508-Control.

[Chinese PDF](https://raw.githubusercontent.com/Mingyang-Sheep/RoboMaster-A-iBUS-M3508-Control/main/c620%E7%94%B5%E8%B0%83%E4%BD%BF%E7%94%A8%E7%A8%8B%E5%BA%8F%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Repo](https://github.com/Mingyang-Sheep/RoboMaster-A-iBUS-M3508-Control) · 7 pages

## Key points

- Pick one control method, CAN or PWM, and wire only that one. The guide warns that connecting both signal cables at once makes the ESC misbehave.
- Over CAN, the C620 closes only the current loop. Your firmware must read motor speed back from the ESC and run its own speed PID.
- Over PWM, the ESC closes the speed loop itself. You only send a valid PWM signal, and its pulse width sets the motor speed.
- Wiring: join ESC and M3508 with the three phase wires and the 7-pin data cable, and power the ESC from the board's 24 V output. Signal goes by 2-pin cable to CAN1, or by 3-pin cable to one of the PWM ports C1 to C4 (TIM5).
- Power the setup from a robot battery, not a bench supply. The guide says motor back-EMF on a bench supply can break down the board's power protection diode.
- The project uses Keil5, STM32CubeMX, the HAL library and FreeRTOS. CubeMX needs a Java runtime and the STM32F4 firmware pack; without the pack it cannot generate the initialization code.
- Control code is in StartDefaultTask in freertos.c. Define CAN_CONTROL or PWM_CONTROL and comment out the other, then rebuild and flash. Buttons on the board change the speed.
- In the CAN flowchart, a receive interrupt reads motor speed while the main loop checks the buttons, computes the PID and sends the output to the ESC, timed by a 10 ms wait. CAN filter, send and receive code is in bsp_can; the PID code is in pid.c/h.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Demo purpose, Keil5 and CubeMX setup, F4 firmware pack |
| 3-4 | Wiring for CAN or PWM, 24 V power, PWM pin location |
| 4-5 | Project structure, added files, CAN versus PWM control loops |
| 6 | CAN speed-loop flowchart |
| 6-7 | Steps to run each mode, battery warning |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
