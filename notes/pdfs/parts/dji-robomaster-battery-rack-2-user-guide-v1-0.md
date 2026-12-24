# DJI RoboMaster Battery Rack 2 User Guide (v1.0)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811049 -->
<!-- section: parts/batteries -->
<!-- about: Official DJI manual, with full English text, for the Battery Rack 2: mounting, status light codes, 35 A limit and I2C battery data registers. -->

DJI's official v1.0 manual for the Battery Rack 2, the holder that locks a RoboMaster battery to a robot and passes out its power. The PDF is bilingual: a complete English version starts on page 10. Copyright is 2024; no season is stated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ef88d5d219b44015ad4bfcd90f7a4bfc1760861514819/RoboMaster%20%E7%94%B5%E6%B1%A0%E6%9E%B6%202%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811049) · 17 pages · DJI RoboMaster (manufacturer)

## Key points

- Ratings: 35 A maximum continuous current, XT60 output connector, 130 g rack weight. The output can feed a robot or the referee system.
- Mounting: M3 threaded holes on five faces, with at least three screws needed. Threads are only 6 mm deep, and longer screws can damage the rack.
- For robots that see vibration or impacts, DJI recommends fitting the included hook-and-loop strap and buckle so the battery cannot come loose and cut power. Foam around the battery is optional.
- Status light, green or orange: green once per second is normal, orange once per second means the battery is not switched on, orange twice per second means it is hot (50 to 75 °C).
- Status light, red, by blinks per second: 1 is a general battery fault, 2 is 75 °C or hotter, 3 is a damaged cell, 4 is a battery hardware fault.
- Battery data is read over I2C at 100 kHz, 7-bit address 0x41. The port has GND, SDA and SCL only. The rack has no pull-ups, so the host must add 4.7 kΩ on both SDA and SCL or the bus may lock up.
- Useful live registers: voltage 0x29 (int32, mV), current 0x2D (int32, mA), temperature 0x31 (int16, 0.1 °C), charge percentage 0x33 (uint8). They refresh every 500 ms.
- Slow registers refresh every 3 s and cover design capacity, cycle count, production date and remaining battery life, which is handy for tracking aging packs.
- Auto shutoff: if output stays at 0.2 A or less, the battery cuts its output 20 minutes after power-on. Bit 0 of register 0x34 reads 0 in this low-current state and 1 above 0.2 A.
- Error register 0x35 has one bit per fault: 6 self-check, 5 cell, 4 low voltage, 3 overheating, 2 overcurrent, 1 discharge overload, 0 short circuit. For bit 1 the English text says over-discharged, but the Chinese text says discharge overload.

## Where to look

| Pages | Topic |
|---|---|
| 10 | English: disclaimer and box contents |
| 11-12 | English: parts, status light codes, port pinouts |
| 12 | English: fitting the strap and buckle |
| 13 | English: mounting holes and dimension drawing |
| 14 | English: inserting the battery and powering on |
| 15 | English: I2C setup and register list |
| 16 | English: bit fields for date, state and errors |
| 17 | English: specifications and product links |
| 2-9 | Chinese version, with hazardous substance table on page 9 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
