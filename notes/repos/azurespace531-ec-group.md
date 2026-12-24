# EC_Group: embedded control study guide and recruiting tasks (team not stated, Sept 2022)

<!-- source: https://github.com/AzureSpace531/EC_Group -->
<!-- section: learning/getting-started -->
<!-- about: Study order and four microcontroller practice tasks for new embedded control members, from C and 8051 to STM32; README and PDF only, no robot code. -->

A README and one PDF that tell new embedded control members what to study (C, number systems, 8051, then STM32) and set four practice tasks. It holds no robot code. The team is not named, and the repository was created and last changed on 2022-09-16.

[Repository](https://github.com/AzureSpace531/EC_Group) · AzureSpace · 2023 · license: not stated · last change 2022-09-16

## What you need

- 8051 board: STC89C52 is the recommended chip for the password lock task
- STM32F1 as the alternative to the STC89C52 for the PWM task
- ESP32 or STM32 also accepted for the password lock task
- LED or small motor to show the PWM output
- Up to 5 buttons, a display, and an LED or buzzer for the password lock
- Infrared remote control parts for task 4 (models not stated)

## Build and run

1. Learn C first: program structure, data types, operators, branches, loops, functions, arrays, structs and pointers. Linked lists come later; basic data structures and algorithms are optional.
2. Learn binary and hexadecimal conversion, bits and bytes, and common ASCII codes (A is 65, a is 97).
3. Study the 8051, which can overlap with C, then STM32. People who already know the 8051 can go straight to STM32.
4. Task 1: write a delay function using the timer overflow interrupt, then call it from an external interrupt handler, for example on a button press, to blink an LED three times.
5. Task 2: output one PWM channel to make a breathing LED or a motor with adjustable speed. Write the important code yourself and comment it to show you understand it.
6. Task 3: build a 4-digit password lock with at most 5 buttons. The user must be able to delete wrong digits, and the display must show prompt, error and success messages.
7. Task 4: build an infrared remote control function in any form.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AzureSpace531/EC_Group/blob/main/README.md) | Role of the embedded control group, study order, links to tutorials, and the four tasks |

## Good to know

- The second file is a PDF embedded control guide with a Chinese file name. Its content was not read for this note.
- Main picks: Weng Kai's introductory C video course (Zhejiang University, icourse163) and a book on learning the 8051 step by step in C. The README also links two introductions to RoboMaster embedded control.
- The linked tutorials, videos and the C course are on Chinese sites (CSDN, Zhihu, Bilibili, cnblogs, icourse163, runoob), so an English-speaking team would need its own replacements.
- The 8051 is taught first because it has fewer peripherals. The README says final embedded development is on STM32F4, but no task requires an STM32F4.
- The README lists mecanum chassis control, spinning, chassis swing, wireless communication, gimbal control and shooting as the group's work, but gives no lessons or code for them.
- The README has no example solutions, wiring diagrams, toolchain setup or deadlines. Task 2 is the only one with a stated check: motor speed or LED brightness must be adjustable.
- No license is stated.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
