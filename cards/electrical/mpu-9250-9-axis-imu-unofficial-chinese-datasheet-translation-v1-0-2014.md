# MPU-9250 9-axis IMU: unofficial Chinese datasheet translation, V1.0 (2014)

<!-- source: https://bbs.robomaster.com/article/1329 -->
<!-- section: electrical/sensors -->
<!-- about: Unofficial Chinese translation of the MPU-9250 9-axis IMU datasheet, covering specs, wiring, I2C/SPI use and wake-on-motion setup. -->

Volunteer Chinese translation of InvenSense's MPU-9250 datasheet, dated December 2014 and shared as a forum post in 2015. It is a general chip reference with nothing specific to RoboMaster. English readers are better served by InvenSense's original English datasheet.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/11/105050rhb6imnmxnb666bm.attach/MPU9250%E4%BA%A7%E5%93%81%E4%B8%AD%E6%96%87%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/1329) · 41 pages

## Key points

- The translator warns that some passages may be inaccurate, and there are visible slips: accelerometer zero offset and noise are listed in degrees per second, and the overview calls the magnetometer output 6-bit. Check values against the English original.
- The 3x3x1 mm QFN package holds two dies: a 3-axis gyro plus 3-axis accelerometer, and an AKM AK8963 magnetometer. An on-chip motion processor (DMP) can do fusion work for the host.
- Gyro ranges are ±250, ±500, ±1000 and ±2000 deg/s, with 131 down to 16.4 LSB per deg/s. Zero offset is typically ±5 deg/s at 25 C and ±30 deg/s over -40 to 85 C, so calibrate bias in firmware.
- Accelerometer ranges are ±2, ±4, ±8 and ±16 g, with 16,384 down to 2,048 LSB/g. The magnetometer covers ±4800 uT at 0.6 uT/LSB in 14-bit mode. The 15 uT/LSB printed on page 6 for 16-bit mode does not fit that range, so do not use it.
- Supply is 2.4-3.6 V on VDD and 1.71 V up to VDD on VDDIO. Full 9-axis operation draws about 3.7 mA; sleep draws 8 uA.
- I2C runs up to 400 kHz at 7-bit address 0x68 or 0x69, chosen by pin AD0, so two chips can share a bus. SPI is 1 MHz for all registers and 20 MHz for reading sensor and interrupt registers only.
- The SPI pins are shared with I2C, so set the I2C_IF_DIS bit soon after start-up when using SPI. In I2C pass-through mode the host reaches the magnetometer directly at address 0x0C.
- Wiring: pin 1 goes to VDDIO, pin 20 to ground, pin 19 stays open, and unused FSYNC goes to ground. The parts list has two 0.1 uF capacitors (REGOUT filter, VDD bypass) and one 10 nF for VDDIO.
- Page 31 gives a register-by-register recipe for wake-on-motion, with a threshold adjustable from 0 to 1020 mg and a wake-up rate from 0.24 to 500 Hz. INT must be wired to a host GPIO. Other register details are in a separate register manual, not in this file.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Overview and feature list |
| 8-10 | Gyro, accelerometer and magnetometer specs |
| 11-14 | Supply current, logic levels, sample rates |
| 15-17 | I2C and SPI timing |
| 18 | Absolute maximum ratings |
| 19-20 | Pinout, typical circuit, capacitor list |
| 21-24 | Block diagram, DMP, auxiliary I2C, self-test |
| 25-26 | I2C and SPI connection schemes |
| 26-28 | Clocking, FIFO, interrupts, power modes, start-up times |
| 29 | Built-in motion features: quaternion, gestures, pedometer |
| 30-31 | Interrupt sources and wake-on-motion setup |
| 32-36 | I2C and SPI protocol details |
| 37-39 | Axis orientation and package dimensions |
| 40 | Reliability tests |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
