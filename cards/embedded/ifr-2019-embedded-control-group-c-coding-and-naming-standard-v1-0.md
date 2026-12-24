# IFR 2019 embedded control group: C coding and naming standard V1.0

<!-- source: https://github.com/Code-Cats/Armor_ImitationControl -->
<!-- section: embedded/tutorials -->
<!-- about: C coding standard for STM32 robot firmware from the IFR control group, with naming rules, comment templates and a project folder layout. -->

A 17-page C style guide for STM32F4 robot firmware in Keil, written by the control group of a team that calls itself IFR for the 2019 season. It covers layout, comments, naming, statements and project folders. It is general coding practice, so rule changes do not affect it.

[Chinese PDF](https://raw.githubusercontent.com/Code-Cats/Armor_ImitationControl/master/2019IFR%E4%BB%A3%E7%A0%81%E5%91%BD%E5%90%8D%E8%A7%84%E8%8C%83V1.0.pdf) · [Repo](https://github.com/Code-Cats/Armor_ImitationControl) · 17 pages · IFR · 2019

## Key points

- Naming by type: Pascal case for functions, global variables, structs and enums; camel case for locals and struct members; all capitals with underscores for macros, constants and enum values. Struct and enum types add the suffix Typedef. File names are all lowercase.
- Function names start with a verb and end with the module they act on, for example WriteByteUart0. Long names may use underscores, as in CAN2_Shoot_Bullet_SendMsg.
- Macros also end with the module name, so CLS_CMD_LCD reads as the clear command for the LCD. Fixed numbers in loops should become named constants.
- State variables should have descriptive names such as WorkState, not a generic Flag. Boolean names should contain Is.
- The sample robot state enum is a useful template: prepare, self-check, calibration, lost frame rate, normal (chassis follows gimbal), waist twist, stop, take projectile, protect and hardware error.
- Layout: lines of about 80 characters, 4-space indents with no tab characters, braces on their own lines, and braces even around a single statement.
- Every file starts with a header giving author, file name, creation date, last change and purpose. Function headers list purpose, inputs, return value, author and the date the test passed. Comments go above the code line; function comments say what, algorithm comments say why.
- Project folders split the STM32 core and library files from a ROBOT folder with APP (application), BSP (initialization and interrupt handlers only), ANALYSIS (low-level data parsing) and ALGO (filters, PID). Page 16 links a template project on GitHub for the STM32F405.
- Include rule: each .c file includes only its own header, and every team-written header includes only main.h. Include guards follow the pattern __CHASSIS_H__.
- Safety habits in the statement chapter: give every switch a default branch, end non-empty cases with break, do not change a loop counter inside the loop, and do not test floats for equality.
- The guide has small conflicts: the case table gives enum types Pascal case, while the enum section asks for all capitals for type and value names. Settle this before adopting it.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Terms, file names and file header |
| 2-4 | Line width, indents, spaces and braces |
| 4-6 | Comment rules and function header example |
| 6-7 | Variable declarations |
| 7-9 | Naming rules and case table |
| 9-10 | Abbreviations, structs and robot state enum |
| 11 | Function and constant names |
| 11-15 | Statement formats: if, for, while, switch, goto |
| 15-16 | Project folder layout and template link |
| 16-17 | Header, include and guard rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
