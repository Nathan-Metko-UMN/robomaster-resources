# HPM6750 dual-core main controller example project, team PIE, season 2023

<!-- source: https://github.com/SakuraHutao/RM2023-PIE-HPM6750 -->
<!-- section: embedded/frameworks -->
<!-- about: PIE's dual-core FreeRTOS template for an HPMicro HPM6750 main controller, with inter-core communication notes and setup code for GPIO, PWM, I2C, SPI, UART and CAN. -->

C firmware template from team PIE for its main controller board based on the HPMicro HPM6750. Both cores can run FreeRTOS, and core0 can use USB CDC. It is a starting project with peripheral setup examples; the README describes no complete robot program.

[Repository](https://github.com/SakuraHutao/RM2023-PIE-HPM6750) · C · PIE (Capital Normal University) · 2023 · license: not stated · last change 2025-03-25

## What you need

- PIE main controller board with an HPMicro HPM6750 (no board files listed)
- FreeRTOS, on core0 and core1
- HPMicro SDK files and toolchain, a subset is copied into `SDK_Support/` (version not stated)
- An IDE that opens `.emProject` files (the SEGGER Embedded Studio format; the README does not name the IDE)
- BMI088 IMU, used as the README's example module

## Build and run

1. Read HPMicro's two-part dual-core introduction (Chinese, linked in the README). The README insists on part 1 before using the template and part 2 before writing inter-core code.
2. Open the project for the core you want to change: `core0.emProject` or `core1.emProject`.
3. To add a driver, copy its files into the matching folder, for example `Module/BMI088`. Then add the header path, source path and files in the settings of the project for the core that uses it.
4. Put FreeRTOS tasks in the `core0` or `core1` folder under `Task/`, and inter-core code in the files of the `Dualcore_task` task that each project has.
5. Enable the matching interrupts for the inter-core method you use, for example `intc_m_enable_irq_with_priority(MBX_IRQ, 2)` and `mbx_enable_intr(MBX, MBX_CR_RWMVIE_MASK)` for receiving single words.
6. Adapt the README setup code for GPIO, PWM, I2C, SPI, UART and CAN to your pins. Some steps are already wrapped in functions in `board.h`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/blob/master/README.md) | Folder overview, inter-core communication notes and peripheral setup code (Chinese text, readable C snippets) |
| [`core0.emProject`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/blob/master/core0.emProject) | Project file for core0 |
| [`core1.emProject`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/blob/master/core1.emProject) | Project file for core1 |
| [`App/`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/tree/master/App) | Main programs for core0 and core1 |
| [`Task/`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/tree/master/Task) | FreeRTOS tasks, split by core |
| [`Module/`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/tree/master/Module) | Drivers for specific hardware modules, including the BMI088 IMU |
| [`Function/`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/tree/master/Function) | Files that implement individual functions |
| [`SDK_Support/`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/tree/master/SDK_Support) | Required files copied from the HPMicro SDK, plus the toolchain |
| [`robofusionlib/`](https://github.com/SakuraHutao/RM2023-PIE-HPM6750/tree/master/robofusionlib) | Not explained in the README; the name suggests a library |

## Good to know

- Three ways to pass data between cores: a single 32-bit mailbox word for small data, a FIFO of four 32-bit words for medium data, and shared RAM.
- For shared RAM, the README advises using the mailbox word as a mutex or semaphore so that both cores avoid accessing the memory at the same time.
- Avoid `printf` in interrupt handlers. If the program hangs around `printf` or `memcpy` under FreeRTOS, the README suggests disabling interrupts or entering a critical section around the call.
- PY and PZ pins need extra pin function setup: PY through PIOC and IOC, PZ through BIOC and IOC.
- Example settings: CAN0 at 1,000,000 baud, SPI0 at 10 MHz, PWM0 at 1 kHz, I2C0 in fast mode. The README says the examples are for reference only.
- The README gives no build, flash or debug steps and no IDE, toolchain or SDK version.
- No schematic, PCB files or full pinout are listed. On another HPM6750 board, check and change every pin assignment.
- No license is stated, so ask the authors about reuse terms.
- The repository was created and last changed on 2025-03-25, although its name refers to 2023. A version log text file with a Chinese name sits at the top level; its content was not reviewed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
