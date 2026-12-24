# RMUL 2021 Jiangsu Roundtable No. 5: Code Framework and Supercapacitor Q&A Notes

<!-- source: https://bbs.robomaster.com/wiki/697214/7850 -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2021 Jiangsu roundtable notes on FreeRTOS task layout, vision communication frames, supercapacitor buck converters and embedded training. -->

Two-page summary of an exchange session for Jiangsu teams in the 2021 University League, dated 2021-01-05: a 50 min guest talk and 25 min of Q&A on FreeRTOS code structure and supercapacitor controllers. The speaker's team is not stated outright. Outline only, no code or schematics; check current capacitor rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202101/05/174808pw4vauaeu88oz2pp.attach/RMUL2021%E6%B1%9F%E8%8B%8F%E5%9C%86%E6%A1%8C%E4%BC%9A%E8%AE%AE%E7%AC%AC%E4%BA%94%E6%9C%9F%E9%97%AE%E7%AD%94%E6%91%98%E5%BD%95.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7850) · 2 pages · 2021

## Key points

- Firmware is split into FreeRTOS tasks for state machine updates, CAN sending, chassis control, gimbal control and remote data, tied together with task notifications. The stated gains are code reuse, easier debugging and easier teamwork.
- The link between vision and embedded control uses four frame types: setup, record, control and feedback. One protocol serves several robot types and is meant to reduce the effect of vision processing delay.
- Supercapacitor controller work is laid out in order: choose asynchronous or synchronous buck, then inductor size, control frequency and control chip, then PID or sliding mode control, then a test procedure. No component values are given.
- Constant-current output from a buck converter is handled with a current loop, built the same way as the constant-voltage loop.
- For the switching MOSFETs, check that the part suits the switching frequency first, then pick low on-resistance to limit heating.
- Capacitance should be as large as the rules allow; the number of cells in series follows from the needed capacity and voltage rating.
- Model-based PID tuning in Simulink is suggested where a model exists. The speaker finds this practical for circuits but hard for motors.
- For live data plots with a wireless debug probe (the ATK-WLDBG is recommended), either bring out a serial port or use the viewer built into STM32CubeIDE.
- Training advice: introduce the competition and the file tree, record video lessons and comment code carefully. New members need not read all the FreeRTOS documentation, only what they need. Southeast University's 2019 recruiting and assessment notes are cited as a reference.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Talk outline: FreeRTOS tasks, vision link, supercapacitor controller, advice for embedded groups |
| 1 | Q&A: DMA double buffer, wireless probe, capacitor sizing, PID tuning |
| 1-2 | Q&A: API functions versus shared variables |
| 2 | Q&A: buck current loop, protocol choice, training, PWM frequency, MOSFET selection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
