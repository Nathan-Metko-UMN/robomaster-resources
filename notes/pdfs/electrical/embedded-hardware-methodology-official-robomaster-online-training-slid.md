# Embedded Hardware Methodology: official RoboMaster online training slides (Nov 2018)

<!-- source: https://bbs.robomaster.com/wiki/697214/4999 -->
<!-- section: electrical/design-skills -->
<!-- about: Official 2018 training slides outlining hardware skills to learn and a board design process from requirements to bring-up, testing and review. -->

A 15-slide deck from RoboMaster's official online training for the 2019 season, dated 2018-11-07. It outlines which skills a hardware engineer should learn and how a circuit board project runs from idea to review. It is an outline with no worked design; tool and chip suggestions date from 2018.

[Chinese PowerPoint file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/19/121617g4zijr4vffr1uguf.attach/%E8%90%9D%E5%8D%9C%E5%BC%80%E4%BC%9A-%E7%A1%AC%E4%BB%B6%E7%94%B5%E8%B7%AF%E6%96%B9%E6%B3%95%E8%AE%BA.pptx) · [Forum post](https://bbs.robomaster.com/wiki/697214/4999) · 15 slides · RoboMaster (official training) · 2019

## Key points

- Skills come in stages: soldering and bench instruments first, then design and simulation software (Altium Designer, Proteus, Multisim, Keil, Matlab), then circuit theory, and finally signal integrity, power integrity, EMC, safety compliance and thermal design.
- For self-study it suggests op-amp and switching-supply calculations, 8051 and STM32 example code, the I2C, SPI, CAN and UART protocols, and learning to read MOSFET and op-amp datasheet parameters.
- First check whether the idea is worth it. For a supercapacitor boost system: is the technology mature, what are the hidden risks, how hard is it to build and debug, is there a more efficient option? Then write the requirements as what, why, where, who and when.
- Compare candidate solutions on performance, cost, compatibility, design and debugging difficulty, and maturity. Vendor reference designs and university tech groups are named as sources.
- Draw a system block diagram early, marking core chips, communication links and peripherals, so that missing pieces and poor choices show up before the schematic.
- Fix the MCU, sensors and drivers at the overall design stage. Favor parts that are common, replaceable, easy to buy, good value, likely to stay in production, and shared across boards.
- Test functions on a dev board or perfboard before the real design, follow design rules and the guidance in each part's datasheet, and have an experienced person review the work.
- Bring up a new board in order: check every supply for shorts to ground, measure every supply voltage, confirm the MCU can be programmed and light an LED, then test drivers, power stages and communication ports.
- After basic function, test at three levels: signals (signal and power integrity), single board (long stress runs, high and low temperature), and the assembled system. Then probe known bugs, risk points and extreme conditions.
- Close each project with a test report, a fault-finding report, and personal and group reviews.

## Where to look

| Slides | Topic |
|---|---|
| 3 | What hardware is and where it is heading |
| 4 | Theory books, forums and channels |
| 5-7 | Skill stages from soldering to signal integrity |
| 9 | Background check and requirements (5W) |
| 10-11 | Choosing a solution, block diagram, chip selection |
| 12 | Schematic, PCB, BOM and assembly |
| 13 | Bring-up order and performance tests |
| 14 | Advanced debugging and project review |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
