# DJI RoboMaster Development Board OLED User Guide, V1.2 (June 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814345 -->
<!-- section: electrical/main-boards -->
<!-- about: Official 2018 DJI guide, with an English section, to the OLED and 5-way button module for Type A and B boards: pinout, dimensions and button voltages. -->

DJI's official guide to the small OLED screen and 5-way button module made for the RoboMaster Development Board Type A and Type B. It dates from June 2018 and already contains a full English section, alongside Chinese and Japanese.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f11c94e4c810413bb1c40140d5e8868b1760801855957/RoboMaster%20%E5%BC%80%E5%8F%91%E6%9D%BFOLED%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814345) · 20 pages · DJI RoboMaster (official) · 2018

## Key points

- The module has a 0.96 inch, 128 x 64 OLED driven by an SH1106G chip over SPI. The screen is meant for showing parameters, and the 5-way button for input while debugging.
- The 7-pin port, left to right: button analog signal, SPI2 MOSI, SPI2 SCK, OLED DC, OLED reset, GND, 3.3 V. The matching 7-pin cable and a press-in 5-way button come in the box.
- It is rated for 3.3 V, 10 mA maximum and 0 to 55 C, and weighs 9 g.
- All five button directions share one analog pin through a resistor divider. Nominal voltages: press 0 V, left 0.68 V, right 1.39 V, up 1.98 V, down 2.64 V.
- Approximate 12-bit ADC readings are 0 (press), 848 (left), 1731 (right), 2458 (up) and 3280 (down). The English and Japanese tables print 7131 for right, which a 12-bit ADC cannot return; the Chinese table has 1731.
- Our check: the button table labels resistances in ohms, but the voltages only work out if they are kilohms (26.1, 73.2, 150, 402) against the 100K pull-up shown in the circuit diagram.
- The mounting drawing gives a 45.5 x 37.5 mm outline, 40 x 32 mm spacing and four 3.5 mm features, which appear to be the mounting holes.
- The guide has no driver code. It sends readers to DJI's RoboMaster GitHub page for samples and to the separate Development Boards User Manual for wiring details.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | English: disclaimer, warnings, introduction, box contents |
| 5 | English: 7-pin port order and parts overview |
| 6 | English: mounting dimensions and usage |
| 7 | English: button voltage table (misprint for right) and specifications |
| 8 | English: button circuit diagram |
| 9-13 | Chinese version; page 12 has the correct button table |
| 14-19 | Japanese version |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
