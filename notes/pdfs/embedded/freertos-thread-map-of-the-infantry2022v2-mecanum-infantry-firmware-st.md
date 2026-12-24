# FreeRTOS Thread Map of the Infantry2022V2 Mecanum Infantry Firmware (STM32F407), 2022

<!-- source: https://github.com/KGYu0293/Infantry2022V2_mecanum_f407 -->
<!-- section: embedded/robot-code -->
<!-- about: One-page map of the FreeRTOS tasks in a 2022 mecanum infantry firmware, split by gimbal board and chassis board. -->

One-page mind map, dated 3 May 2022, of the FreeRTOS threads in the Infantry2022V2 mecanum infantry firmware. It names each task, the loop function it calls and its job. The file does not name the team. Useful as a guide to Src/freertos.c in the repository.

[Chinese PDF](https://raw.githubusercontent.com/KGYu0293/Infantry2022V2_mecanum_f407/master/Tutorials/%E6%A1%86%E6%9E%B6FreeRTOS%E7%BA%BF%E7%A8%8B.pdf) · [Repo](https://github.com/KGYu0293/Infantry2022V2_mecanum_f407) · 1 page · 2022

## Key points

- Nine tasks are listed for Src/freertos.c: default, IMU, log, motor, monitor, robot command, supercapacitor, referee receive and referee send. Each calls one HAL_ or APP_ loop function, except the default task, which lists two (APP_Layer_default_loop and HAL_Buzzer_Loop).
- StartRobotCMDTask runs APP_Loop, the main robot thread. On the gimbal board it updates the command, gimbal and shooter modules; on the chassis board it updates the command and chassis modules.
- Each board's command module checks for lost links (board-to-board, remote control), then decides whether to stop or run. It sends CAN data to the other board and passes orders to local modules through a publisher.
- The gimbal board's command module also picks between remote-control and keyboard-and-mouse modes. The chassis board's command module also draws the operator UI.
- The chassis module takes its orders from the command module: it sets supercapacitor power, applies chassis power control, solves the chassis motion and drives the motors. Gimbal, shooter and chassis modules each check for motor dropouts.
- Motor PID calculation and CAN sending sit in their own thread (HAL_Motor_Calc_Loop), separate from the control logic. IMU attitude solving runs at 500 Hz, the only rate given.
- Support threads: a watchdog for lost peripherals, a logger that writes to an RTT terminal or SD card, a supercapacitor command sender, and separate referee system receive and send threads. The default task handles the buzzer.
- The map gives no task priorities, stack sizes or other loop periods; look for those in the source code.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Full thread map: tasks, loop functions, and gimbal board and chassis board modules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
