# STM32H7 Tutorial 2: Receiving DJI DT7 Remote Data (SBUS/DBUS) with DMA Double Buffers (2024)

<!-- source: https://bbs.robomaster.com/article/49254 -->
<!-- section: embedded/drivers -->
<!-- about: Tutorial with code for receiving DJI DT7 remote data on an STM32H7 (DAMIAO MC-02) using UART idle interrupts and DMA double buffers. -->

A 26-page tutorial dated 2024-09-19 by a RoboMaster team member (team not named). It ports DT7 remote reception from the DJI Type C board to a DAMIAO MC-02 board with an STM32H7, covering CubeMX setup, register-level DMA code and the interrupt handler.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/3bb6e333eaa2478fb4f1275986567aaa/STM32H7%E7%B3%BB%E5%88%97%E6%95%99%E7%A8%8B2%20%20%E4%BD%BF%E7%94%A8DMA%E5%8F%8C%E7%BC%93%E5%86%B2%E5%8C%BA%E6%8E%A5%E6%94%B6DJI%20DT7%E9%81%A5%E6%8E%A7%E5%99%A8%E6%95%B0%E6%8D%AE%28SBUSDBUS%E5%8D%8F%E8%AE%AE%29.pdf) · [Forum post](https://bbs.robomaster.com/article/49254) · 26 pages

## Key points

- Main fix: on the H7 the UART word length must be 9 bits, because CubeMX counts the parity bit in it (8 data + 1 parity). The 8-bit setting carried over from the Type C board gave shifted data and lost the first bytes.
- Working UART5 settings: 100000 baud, 9-bit word, even parity, 2 stop bits. The author found that only the word length really mattered in tests, and admits not knowing why 8 bits works on the Type C board.
- SBUS signal levels are inverted relative to TTL. The inversion must be done in hardware, since software can only flip the data bits, not the parity and stop bits.
- On the MC-02 the SBUS port is UART5_RX on PD2 with a 5 V supply. CubeMX assigns PB12 by default, so the pin must be moved by hand; the author also notes that the board manual's table wrongly says PC02.
- CubeMX DMA settings: add UART5_RX, priority Very High so remote data goes first, mode Circular, and enable the UART5 global interrupt.
- Buffers are a 2 x 18 byte array, one DT7 frame each, but the DMA count is set to 36. The HAL idle handler skips its callback when the remaining count is 0, so a count of 18 would never trigger it.
- Handler sequence on each idle interrupt: read the CT bit to see which buffer filled, disable DMA, flip CT, reset the count to 36, decode only if 18 bytes arrived, then enable DMA again. Forgetting the last step stops reception.
- DMA must be disabled, and the EN bit confirmed clear, before writing the source and destination addresses. The H7 receive register is RDR, while the F4 uses DR.
- HAL already offers HAL_DMAEx_MultiBufferStart, which takes the same parameters as the hand-written register setup. The author reports that it also works.
- DMA cannot reach DTCM (0x20000000, 128 KB) on this chip. For a first bring-up the author turns off Cache and MPU and moves variables to SRAM at 0x24000000 by unchecking IRAM1 in Keil.
- Quick check: push the left stick fully down and confirm the decoded value is -660. The decoding function itself is not printed; readers are sent to the Type C board example.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | SBUS vs DBUS and the 9-bit word length fix |
| 3-7 | CubeMX setup: UART5, interrupt, DMA, pin PD2 |
| 7-8 | Why use DMA double buffers |
| 9 | Full initialization code |
| 10-17 | Initialization explained register by register |
| 17-18 | Alternative using the HAL multi-buffer function |
| 19-22 | How the HAL idle interrupt reaches the callback |
| 22-24 | Callback and buffer-switching code |
| 25 | DMA and DTCM memory conflict, Keil setting |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
