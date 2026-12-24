# awesome-es: embedded systems study roadmap and link list, UESTC software students

<!-- source: https://github.com/UESTC404/awesome-es -->
<!-- section: learning/embedded-courses -->
<!-- about: Study roadmap and link list for embedded systems, from C and STM32 to RTOS and Linux drivers, by UESTC software students; general material with no robot code, last changed January 2022. -->

A single-page reading list for undergraduates learning computer architecture and embedded development, kept by the UESTC404 student group at UESTC's School of Software. It has a semester plan, a skill map and links to books, courses and code. It contains no robot code and is not specific to RoboMaster.

[Repository](https://github.com/UESTC404/awesome-es) · license: not stated · last change 2022-01-17

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/UESTC404/awesome-es/blob/master/README.md) | The whole project: semester plan, skill map, then link tables by topic (C, C++, tools, STM32, embedded Linux, RTOS, past student projects) |

## Good to know

- Year 1 of the plan: C and first STM32 or 8051 work, then data structures, bare-metal STM32, Linux use and a project.
- Year 2: ARM architecture, STM32 applications and computer organization, then C++, RTOS, operating systems, Linux system programming and networks. Year 3: compilers, Linux kernel and drivers, then an internship, lab research or exchange.
- Its method for learning an STM32 peripheral: study the hardware and clock bus, then the protocol, then the registers in the user manual, then copy the structure of sample code, then write your own driver.
- The most direct RoboMaster link is the RT-Thread board support package for the STM32F427 RoboMaster A board: https://github.com/RT-Thread/rt-thread/tree/master/bsp/stm32/stm32f427-robomaster-a. RoboMaster itself appears only as a suggested competition.
- English readers can use several links directly: MIT Missing Semester, the ARM Architecture Reference Manual, the uC/OS-III book for STM32, and Hello AI World for NVIDIA Jetson. Many other links lead to Chinese pages; most books link to Douban, a Chinese book site.
- Motors, ESCs, FOC, sensors and PCB design are named in the skill map but have no links or teaching material. The Keil, STM32Cube and JTAG debugger entries are names only.
- The student projects listed are four quadcopters (STM32F411, STM32F401RE, a ROS visual SLAM one and a FreeRTOS one) and a Raspberry Pi recognition robot using TensorFlow. Each is in its own repository.
- Last changed in January 2022, so some links and tool advice may be out of date. No license is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
