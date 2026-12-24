# Making Keil's AC6 compiler work with FreeRTOS on STM32CubeMX projects (2024)

<!-- source: https://bbs.robomaster.com/article/18268 -->
<!-- section: embedded/tools -->
<!-- about: Short guide to fixing AC6 compiler errors in Keil when an STM32CubeMX project uses FreeRTOS, by replacing the port files; builds ran about 8 times faster than AC5. -->

A 4-page how-to dated 2024-08-23, team not stated, for STM32 developers using Keil. It fixes the flood of build errors that appears when a CubeMX project with FreeRTOS is switched from the AC5 compiler to AC6.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/88905e020cc449d4882c366910de4de9.pdf) · [Forum post](https://bbs.robomaster.com/article/18268) · 4 pages

## Key points

- Why switch: the author measured about 8 times faster builds with AC6 than AC5 on the same project, and says AC6 also optimizes the DSP library (arm_math) better. The work was prompted by slow AC5 builds on an STM32H723VGT6.
- New Keil installs no longer include AC5, so staying on it means adding the ARMCC folder by hand each time.
- Bare-metal projects build with AC6 as they are. The errors only start once FreeRTOS is enabled, and the cure is to swap the FreeRTOS port files.
- Step 1: in CubeMX, open Project Manager and read the Firmware Relative Path. In that package, go to Middlewares > Third_Party > FreeRTOS > Source > portable. The example uses the F4 package V1.27.1, but other versions are fine.
- Step 2: copy everything in the GCC folder into the RVDS folder, overwriting files with the same name. This changes the shared CubeMX package, so keep a backup of RVDS if you still need AC5 builds (our advice, not in the guide).
- Step 3: copy the updated ARM_CM4F folder over the one in your own project, choose AC6 in Keil's target options, and rebuild.
- The steps shown are for a Cortex-M4F (STM32F4) project. The guide mentions the H723 but does not show which port folder to use for that chip.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Reason for switching and AC5 vs AC6 build time comparison |
| 2 | Finding the CubeMX firmware package and the FreeRTOS port folder |
| 2-3 | Copying the GCC port files over the RVDS ones |
| 4 | Replacing ARM_CM4F in the project and selecting AC6 in Keil |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
