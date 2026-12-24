# Embedded Control Group Starter Guide and Recruit Tasks (AzureSpace531 EC_Group, Sept 2022)

<!-- source: https://github.com/AzureSpace531/EC_Group -->
<!-- section: team-admin/recruiting -->
<!-- about: Short beginner guide for embedded control recruits: a C, 8051 and STM32 study path plus four hands-on microcontroller tasks. -->

A 7-page self-study guide with four entry tasks for recruits to a RoboMaster embedded control group, dated September 2022. It comes from the GitHub repository AzureSpace531/EC_Group; the document does not name the team or school. It is beginner material and does not depend on season rules.

[Chinese PDF](https://raw.githubusercontent.com/AzureSpace531/EC_Group/main/%E7%94%B5%E6%8E%A7%E6%8C%87%E5%BC%95.pdf) · [Repo](https://github.com/AzureSpace531/EC_Group) · 7 pages · Not stated (GitHub: AzureSpace531)

## Key points

- Learning order: C first, then an 8-bit 8051 microcontroller, then STM32. 8051 study can run in parallel with C. The group's final platform is the STM32F4, and recruits who already know the 8051 can go straight to STM32.
- Reason for starting on the 8051: it has fewer peripherals and is easier to pick up. The guide lists SPI, PWM and DMA as common STM32 peripherals on top of the GPIO, timer, interrupt, USART, I2C and ADC basics.
- C checklist: program structure, data types, operators, conditions, loops, functions, arrays, structs and pointers. Linked lists get a brief look, and data structures and algorithms are optional extras.
- Number basics expected of recruits: convert between binary and hexadecimal, know bits and bytes, and remember common ASCII codes such as A = 65 and a = 97.
- Task 1: write a delay function using the timer overflow interrupt, then have a button trigger an external interrupt whose handler calls that delay to flash an LED three times.
- Task 2: output one PWM channel from an STC89C52 or STM32F1 to make a breathing LED or variable-speed motor. Online examples are allowed, but recruits must write the key parts themselves and comment them to show understanding.
- Task 3: build a 4-digit code lock with a display, using at most 5 buttons. Users must be able to delete a wrong digit; a wrong code shows an error and resets the prompt, a correct one triggers an LED or buzzer. 8051, ESP32 or STM32 are all allowed.
- Task 4: build any infrared remote control function, in any form. Two blog posts and a video are listed as help.
- Most of the teaching sits in outside Chinese links (Bilibili, Zhihu, CSDN, a Zhejiang University C course), so the task list is the part a non-Chinese team can reuse most directly.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Contents and what the embedded control group does |
| 1-2 | Links: RoboMaster control intros, 8051, STM32, C |
| 2-3 | C language study checklist |
| 3-5 | Binary, hexadecimal, data units, ASCII |
| 5 | Microcontroller basics, 8051 versus STM32 |
| 6 | The four recruit tasks and infrared links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
