# UBC 2020 infantry firmware for STM32

<!-- source: https://github.com/ubcrm/embed -->
<!-- section: embedded/robot-code -->
<!-- about: Known problems and fixes from the issue threads of ubcrm/embed. -->

C code for a 2020 standard robot with separate FreeRTOS tasks for inertial navigation, chassis, gimbal, shooter and vision. A separate 2019 archive also holds power rune vision code in Python. Little documentation.

[Repository](https://github.com/ubcrm/embed) · C · Pacific Spirit (University of British Columbia) · 2020 · license: not stated · last change 2020-05-24

## Known problems and fixes

- **chassis_task shows up under the wrong RTOS task name in start_task.c** The xTaskCreate() call for chassis_task had INS_task as its name, a copy and paste slip. Give it its own name. The author fixed it in the PID branch, to reach master by pull request. ([issue 5](https://github.com/ubcrm/embed/issues/5))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
