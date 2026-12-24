# Xingchen (Astra) team, Beijing Information S&T University: 2025 new member training outline

<!-- source: https://bbs.robomaster.com/article/344339 -->
<!-- section: team-admin/training -->
<!-- about: Four-group training outline for 2025 recruits, with lesson order, homework tasks and links; the slides themselves are not included. -->

Course page exported to PDF from the Xingchen team at Beijing Information Science and Technology University, for 2025 season recruits. It lists lessons, homework and links for the mechanical, embedded control, vision and hardware groups. Slides are only named, not included, and later lessons are unfinished.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/6112b90b2b424ee39a9bee46b1508305/RM2025%20%E6%96%B0%E7%94%9F%E5%9F%B9%E8%AE%AD.pdf) · [Forum post](https://bbs.robomaster.com/article/344339) · 28 pages · Xingchen (Astra), Beijing Information Science and Technology University · 2025

## Key points

- Most units follow one pattern: a preparation step for software installs, then short lessons with slides, then a small homework task. Many tasks have a countdown deadline and are handed in by group chat or email.
- Mechanical has four units: machining and standard parts, gear trains and shafts, suspension (with motors and drivetrain), and frame design. A one-month assessment follows. The gear unit is marked as skip for now, pending revision.
- First CAD task: model a 50 mm die in SolidWorks using extrude and extruded cut, with 5 mm edge fillets. Later tasks include drawing a sketch, assembling supplied parts and choosing a motor.
- Embedded control starts with five C exercises: odd or even, sum from 1 to N, primes below N, Fibonacci, and a 1 to 100 guessing game that counts attempts.
- The microcontroller unit uses Arduino first: light two LEDs, switch an LED with a button, then turn one on at a light-sensor threshold. Recruits then use Keil 5 and STM32CubeMX to generate an STM32F407IGx project, flash it, and write an addition function in the main code.
- The next STM32 homework is a running-light sequence on pins PA1, PB2 and PC13. CAN, PID tuning and FreeRTOS appear only as headings with no content.
- Vision setup is Ubuntu 20.04, with dual boot preferred over a virtual machine and at least 50 GB of disk, plus CMake, VS Code and OpenCV 4.8 or 4.9. Auto-aim is written in C++, navigation uses ROS, and radar station work uses Python.
- Vision homework builds up from installing Ubuntu, to a CMake project compiled in a build directory, to a classical OpenCV program that boxes only the armor plate in a supplied image. The linked sample code needs changes to do this.
- Hardware covers PCB drawing with JLC (JLCPCB) tools, basic components, and multimeter and oscilloscope use, leading to a simple power distribution board. LED and voltage sampling lessons are headings only.
- Useful as a template for a training syllabus rather than as teaching material: the quiz questions, figures and slides are missing from the PDF, and many links go to Chinese blogs, Bilibili and Tencent Meeting recordings.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Captain's welcome |
| 2-10 | Mechanical: setup, machining lesson, quiz forms, CAD die task |
| 10-13 | Mechanical: gear trains, suspension, frame, assessment |
| 13-15 | Embedded control: installs and C exercises |
| 15-17 | Embedded control: Arduino basics and sensor task |
| 17-18 | Embedded control: STM32, CubeMX, running lights |
| 18-19 | Vision: Ubuntu, CMake, VS Code, OpenCV setup |
| 19-21 | Vision: Linux, C++ reading list, CMake homework |
| 21-23 | Vision: armor plate image task, Kalman filter slides |
| 23-25 | Hardware: JLC tools and PCB basics |
| 25-27 | Hardware: components, meters, power distribution board |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
