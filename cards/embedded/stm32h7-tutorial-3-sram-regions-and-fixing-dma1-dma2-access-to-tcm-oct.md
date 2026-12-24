# STM32H7 Tutorial 3: SRAM Regions and Fixing DMA1/DMA2 Access to TCM (Oct 2024)

<!-- source: https://bbs.robomaster.com/article/55648 -->
<!-- section: embedded/tutorials -->
<!-- about: Tutorial on STM32H723 memory regions, which DMA controllers reach each one, and how to place DMA buffers in AXI SRAM with a Keil scatter file. -->

An 11-page tutorial dated 2024-10-31, third in an STM32H7 series; the author's team is not stated. It uses the STM32H723VGT6 on the DAMIAO MC-02 board and Keil MDK to show why DMA reception fails when buffers sit in DTCM, and how to place them elsewhere.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/f932dd4fe18b42a6b398ca2379066a65/STM32H7%E7%B3%BB%E5%88%97%E6%95%99%E7%A8%8B3%20SRAM%E5%8C%BA%E8%AF%A6%E8%A7%A3%E5%92%8CDMA%E6%97%A0%E6%B3%95%E8%AE%BF%E9%97%AETCM%E7%9A%84%E8%A7%A3%E5%86%B3%E6%96%B9%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/55648) · 11 pages

## Key points

- Symptom to recognize: with all variables defaulting to DTCM (0x20000000), the DT7 remote receiver on UART5 delivers no data, because its DMA2 stream cannot reach DTCM.
- Memory map given for the H723: ITCM 64 KB at 0x00000000, DTCM 128 KB at 0x20000000, AXI SRAM 128 KB at 0x24000000, SRAM1 16 KB at 0x30000000, SRAM2 16 KB at 0x30004000, SRAM4 16 KB at 0x38000000. Another 192 KB can be assigned to either ITCM or AXI SRAM.
- DMA access: ITCM and DTCM work only with MDMA. AXI SRAM, SRAM1 and SRAM2 work with MDMA, DMA1 and DMA2 but not BDMA. SRAM4 works with all of them.
- Speed test: a FreeRTOS gyro attitude task heavy in matrix math took about 400 us with data in AXI SRAM and about 200 us in DTCM, measured with SEGGER SystemView. TCM runs at core speed, ordinary SRAM at about half.
- Recommended split: keep core math and RTOS data in TCM, and put DMA buffers and bulk data such as remote control and referee system frames in AXI SRAM. The author expects 128 KB + 128 KB to be enough for a RoboMaster robot.
- Quick fix: a GCC-style section attribute pins one buffer to a fixed address in AXI SRAM. It does not scale: a second buffer given the same address causes a build error, so you must work out each offset by hand.
- Better fix: edit the .sct scatter file in the MDK-ARM project folder to add named regions for AXI SRAM, SRAM1, SRAM2 and SRAM4. Tag each buffer with a region name and the linker assigns addresses itself.
- Easy step to miss: in Keil's Linker tab, untick "Use Memory Layout from Target Dialog" and select the edited .sct file. Then check the variable addresses in Debug.
- The author says the next part will use the cache to bring the same gyro task under 100 us. This document does not cover cache setup.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | TCM: addresses, sizes and purpose |
| 2-3 | DTCM versus AXI SRAM timing test |
| 3-4 | AXI SRAM, SRAM1, SRAM2, SRAM4 and their DMA support |
| 4-5 | Summary and recommended memory split |
| 5-7 | Keil target settings and the fixed-address method |
| 8-9 | Scatter file with named regions (code) and the Linker tab checkbox |
| 10-11 | Selecting the scatter file and buffer placement example (code) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
