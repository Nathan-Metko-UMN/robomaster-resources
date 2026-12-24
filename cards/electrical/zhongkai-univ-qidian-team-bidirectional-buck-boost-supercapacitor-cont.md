# Zhongkai Univ. Qidian team: bidirectional buck-boost supercapacitor controller report

<!-- source: https://github.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying -->
<!-- section: electrical/supercapacitors -->
<!-- about: Design report for a low-cost STM32F334 bidirectional buck-boost supercapacitor controller, with part choices, loop tuning, CAN protocol, test results and known faults. -->

Design report for a low-cost supercapacitor controller by the Qidian team of Zhongkai University of Agriculture and Engineering. It reworks an earlier 0bug team design. The text gives no season but was written after the 2023 electronics design contest, so check power limits against current rules.

[Chinese PDF](https://raw.githubusercontent.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying/main/%E5%8F%82%E8%80%83%E6%96%87%E6%A1%A3/Robomaster/%E7%A1%AC%E4%BB%B6/%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9/super-capacitor-control-board-master/super-capacitor-control-board-master/%E5%9F%BA%E4%BA%8E%E5%8F%8C%E5%90%91Buck-Boost%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9%E6%8E%A7%E5%88%B6%E5%99%A8%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.pdf) · [Repo](https://github.com/RUOLINGDADA/Robomaster-for-VS-Code-Studying) · 13 pages · Qidian team, Zhongkai University of Agriculture and Engineering

## Key points

- Topology: the capacitor bank connects through one bidirectional buck-boost stage in parallel with the chassis supply. It was chosen over a capacitor wired directly to the chassis (voltage sags, ESCs cut out) and over two-stage buck-then-boost (more loss, no recovery of motor back-EMF).
- The team removed 0bug's ideal diode so back-EMF can return to the battery. In robot tests a single TVS could not absorb the energy spikes, and several TVS parts blew.
- Main parts: STM32F334C8T6 (about 30 RMB, has the HRTIM timer), UCC27211 drivers, BSC070N10NS5 MOSFETs, a 15 uH inductor with 23 A saturation current, and four 220 uF electrolytic plus three 10 uF ceramic capacitors.
- Sensing: INA199A2 amplifiers (1.32 RMB, against 16 RMB for the INA240) on 1 mOhm low-side shunts, biased at half of 3.3 V to read negative current. GS8552 differential amplifiers read voltage.
- Control: outer voltage loop, inner current loop, and a power loop that caps the current target. PWM is 100 kHz and the loop runs at 50 kHz. Crossover is 1/20 of switching frequency for current, and 1/5 of that for voltage, both with 75 degrees phase margin.
- Firmware has no RTOS. The power loop runs in the top-priority HRTIM interrupt, with hot code and variables in CCM RAM. DMA cannot reach CCM RAM on this chip, so DMA buffers must stay out of it.
- CAN runs at 1 Mbps with IDs 0x02E (buffer energy), 0x02F (settings) and 0x030 (feedback). If buffer data stops for over 1 s, the board drops the energy loop and uses the last power setting minus 5 W.
- Check the CAN table before copying it: the compensation limit is described as an unsigned 8-bit value with a default of 300, which does not fit in 8 bits.
- Bench results: about 87% average and 91% peak efficiency, up to about 4 W above the power setpoint, and 76.7 mV maximum ripple. Below 10 V on the capacitors it cannot fully cover excess power.
- Admitted faults: a loose screw between the stacked control and power boards burned a control board at a match, the board reaches 60-70 C even with a heatsink, idle draw is up to 2 W, and fake UCC27211 chips are common.
- The bank is nine 2.7 V 60 F cells (24.3 V maximum). Soft start prevents useful compensation during fast unloaded turns and when a balancing robot crosses bumpy road. The author suggests improving or removing it.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Comparison of four topologies and the block diagram |
| 3-4 | Choice of MCU, sensing circuit and auxiliary supplies |
| 5-6 | Inductor, capacitor, driver and MOSFET sizing |
| 6-7 | Sampling circuit, interfaces and PCB layout advice |
| 7-8 | Firmware structure and interrupt priorities |
| 8-9 | Voltage and current loop design with PI gains |
| 10 | Power limit loop using buffer energy |
| 10-12 | CAN message formats and status flags |
| 12 | Test results |
| 12-13 | Known faults and planned improvements |
| 13 | Development history and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
