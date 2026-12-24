# SmartRobot 120 W Wireless Charging Open-Source Report (SDUST, 2025 season)

<!-- source: https://bbs.robomaster.com/article/811703 -->
<!-- section: electrical/wireless-charging -->
<!-- about: First-version 120 W wireless charger for infantry supercapacitors, covering the inverter, phase shift control, LCC-S theory and why it did not help at the 2025 national finals. -->

Report from September 2025 by team SmartRobot on its first 120 W wireless charger, which feeds an infantry robot's supercapacitors. It was built in about a month after the 2025 regional. The authors call it barely usable, so read it as a starting point.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5a517e4c3087491191b182fd2acbf17d1758791171751/%E5%B1%B1%E7%A7%91%E5%A4%A7SmartRobot%E6%88%98%E9%98%9F%E6%97%A0%E7%BA%BF%E5%85%85%E7%94%B5%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A%284%29.pdf) · [Forum post](https://bbs.robomaster.com/article/811703) · 20 pages · SmartRobot, Shandong University of Science and Technology · 2025

## Key points

- Power path: 24 V DC input, full-bridge inverter, LCC-S resonant coils, full-bridge rectifier, digital buck converter, supercapacitors. An RFID tag on the receiver must be verified before the transmitter starts.
- Both boards use an STM32F334R8T6 and SLM27211 gate drivers. The team says the smaller STM32F334C8T6 would be enough.
- The transmitter switches at 110 kHz using four BSC070N10NS3G MOSFETs, chosen to match the team's power control board. Gates turn on slowly and off fast through a resistor in parallel with an LL4148 diode. The next version should move to 148 kHz for more power.
- Input power is limited by phase shift: the left bridge leg stays at 50% duty while HRTIM compare values 3 and 4 move the right leg. Voltage and current PIDs run in parallel and the smaller output is used. Page 11 is inconsistent about which phase direction raises power, so check the sign before reusing it.
- Why LCC on the transmitter: with plain series compensation, transmitter current surges when the receiver moves away and can burn parts. LCC makes that current independent of coupling, and receiver voltage then depends on mutual inductance, not load.
- The receiver rectifier uses paired parallel diodes and three 330 uF aluminum electrolytic capacitors. The team reports acceptable temperatures at full load but gives no figures. A diode after the buck stage blocks backflow from the capacitors.
- Integration problem: the power control board could fill the capacitors before the robot had lined up with the charger. The stopgap is an operator key that limits the board's charging current but leaves discharge unrestricted. The team wants to automate this later.
- It passed inspection at the 2025 national finals but gave no real benefit. The infantry failed to detect the supply zone RFID while charging, so chassis energy did not rise. Alignment also took too long for a 7-minute match, and the team stopped using it.
- Admitted weak points: an oversized receiver PCB that is hard to mount, little layout, thermal or long-term testing, and no foreign object detection or coil recognition.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Background and overall system diagram |
| 3-5 | Transmitter block diagram, power limiting and board photos |
| 5-7 | Full-bridge circuit, MOSFETs and gate drive |
| 7-9 | How phase shift control works, with waveforms |
| 9-11 | HRTIM timer setup and phase shift control code |
| 12-14 | Receiver boards, buck stage, rectifier and filtering |
| 15-17 | Series and LCC compensation theory |
| 17-18 | Planned improvements and the capacitor charging conflict |
| 19 | National finals result and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
