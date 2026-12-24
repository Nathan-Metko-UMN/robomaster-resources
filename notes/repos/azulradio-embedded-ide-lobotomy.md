# Embedded IDE Lobotomy: guide to MCU programming with command-line tools instead of an IDE

<!-- source: https://github.com/AzulRadio/Embedded-IDE-Lobotomy -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner guide in English and Chinese to building, flashing and debugging MCU firmware with command-line tools instead of an IDE, with an `illini-robomaster` case analysis. -->

A written beginner's guide by GitHub user AzulRadio, in full English and Chinese versions. It explains what an embedded IDE does between source code and a running MCU program, and replaces each step with open-source command-line tools. It is not robot code and targets no specific robot.

[Repository](https://github.com/AzulRadio/Embedded-IDE-Lobotomy) · license: not stated · last change 2024-11-05

## What you need

- Working knowledge of Unix/Linux
- Basic C
- Experience loading programs onto an MCU with a JTAG/SWD loader
- Rough idea of machine code, assembly, and how a CPU works with memory
- Tools named in the index: makefile, CMake, a cross-compile toolchain, OpenOCD, GDB

## Build and run

1. Nothing to build or flash is listed at the top level. Open `Embedded_IDE_Lobotomy_EN.md` and read it in order.
2. Follow the external tutorials it cites as you go; the author treats them as part of the guide.

## Where things are

| Path | What is there |
|---|---|
| [`Embedded_IDE_Lobotomy_EN.md`](https://github.com/AzulRadio/Embedded-IDE-Lobotomy/blob/main/Embedded_IDE_Lobotomy_EN.md) | Full guide in English; start here |
| [`Embedded_IDE_Lobotomy_ZH.md`](https://github.com/AzulRadio/Embedded-IDE-Lobotomy/blob/main/Embedded_IDE_Lobotomy_ZH.md) | Full guide in Chinese |
| [`README.md`](https://github.com/AzulRadio/Embedded-IDE-Lobotomy/blob/main/README.md) | Purpose, target reader and topic index in both languages |
| [`resource/`](https://github.com/AzulRadio/Embedded-IDE-Lobotomy/tree/main/resource) | Supporting files for the guide; contents not described in the README |

## Good to know

- Topics: compiling from the command line on a PC, the 4 layers of libraries needed to control MCU peripherals, makefile and CMake, cross-compiling and toolchains, what is inside a loader/debug probe, and how debugging works (OpenOCD, GDB, gdb server).
- The RoboMaster link is the last index item, a case analysis of `illini-robomaster`. The README does not say what that project contains.
- The author aims for a level a first-year electrical or computer engineering student can follow, and says they are not confident they have learned everything about IDEs.
- The README names Code Composer Studio, Keil and STM32CubeIDE as examples of clumsy, confusing IDEs. It does not state a board, MCU model or tool versions.
- The author says the guide is also useful if you keep your IDE and only want to learn how it works or replace some parts of it.
- Stated reasons to drop the IDE include a more flexible file structure, better Git/GitHub compatibility, any editor, easier unit tests, and piping debug prints to other command-line tools.
- No license is stated, so ask the author before copying the text into team documents.
- The repository was created on 2024-10-22 and last changed on 2024-11-05.
- This note is based on the README and file list only; the guide text itself was not reviewed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
