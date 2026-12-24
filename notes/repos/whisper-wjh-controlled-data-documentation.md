# Controlled_data_documentation: embedded control study notes and motor manual index

<!-- source: https://github.com/whisper-wjh/Controlled_data_documentation -->
<!-- section: learning/embedded-courses -->
<!-- about: Reading list for new embedded control members with C board, DJI, DAMIAO and LK motor manuals, a wheel-legged paper, and a correction to the LK feedback CAN ID. -->

A reading list for new RoboMaster embedded control members, with links to STM32 courses, attitude estimation and wheel-legged control articles, and stored manuals for DJI, DAMIAO and LK motors. The author's team is not stated. It also has code and driver folders that the README does not describe.

[Repository](https://github.com/whisper-wjh/Controlled_data_documentation) · C · license: not stated · last change 2026-04-15

## What you need

- RoboMaster Development Board Type C (the board its tutorial and manual cover)
- DJI motors covered: M2006, M3508, GM6020
- DJI C620 ESC
- DAMIAO motors, with the maker's debugging tool
- LK (Lingkong) motors, with the maker's PC software

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/whisper-wjh/Controlled_data_documentation/blob/main/readme.md) | The full reading list, grouped by topic: STM32, embedded control, attitude estimation, Markdown, DAMIAO, DJI and LK motors, wheel-legged robots, and problems solved |
| Reference documents folder (Chinese name) | PDFs linked from the README: C board manual, DJI motor and C620 manuals, DAMIAO tool and CAN protocol guide V1.4, LK document, wheel-legged thesis or paper |
| Code folder (Chinese name) | Contents not described in the README; GitHub reports C as the main language |
| Related drivers folder (Chinese name) | Contents not described in the README |

## Good to know

- LK motors: the author warns that the feedback CAN ID in the LK protocol document is wrong and should be 0x140 + motor ID.
- The README links the LK CAN protocol and the LK PC software manual to the same PDF, whose file name says motor parameters. At least one link may be wrong; the LK download page is also linked.
- The README links the C board embedded software tutorial PDF at the top level, but no such file is listed there, so the link is probably broken. The C board manual link points to the reference documents folder.
- Wheel-legged control: the author says the stored paper by Chen Yang largely matches a linked Zhihu article on balancing infantry control but has a few errors. Trust the article where they differ; the paper is more detailed.
- Problems solved: if two COM ports with the same name appear in the PC software and communication fails, disable the unused port and restart. In C++, a virtual function that is not pure (= 0) must have a definition.
- The attitude estimation entry is a link to a Zhihu article on a quaternion EKF. The README gives no explanation of its own.
- The linked videos and articles are on Chinese sites (Bilibili, Zhihu, Gitee, Runoob). The DJI M3508 and C620 manuals are marked as Chinese, English and Japanese, so they are the easiest to use without Chinese.
- No build, flash or wiring instructions are given, and the README does not say what the code does or which robot it is for.
- No license is stated. The repository was created 2026-03-20 and last changed 2026-04-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
