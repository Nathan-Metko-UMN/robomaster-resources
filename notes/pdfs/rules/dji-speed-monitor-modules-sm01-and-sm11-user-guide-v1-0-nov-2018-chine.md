# DJI Speed Monitor Modules SM01 and SM11 user guide, v1.0 (Nov 2018, Chinese and English)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811827 -->
<!-- section: rules/referee-system -->
<!-- about: DJI manual for the SM01 and SM11 speed monitor modules: dimensions, barrel fit, wiring, LED fault codes, calibration and specs, with full English text. -->

DJI's official manual for the referee system modules that clamp on the barrel and measure muzzle speed and fire rate. It has a full English half. It dates from November 2018 and points to the 2019 referee system manual, so check current rules and hardware before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/59b247b53bf748ecb642a61fb750be341758942137649/RoboMaster%20%E6%B5%8B%E9%80%9F%E6%A8%A1%E5%9D%97%20SM01&SM11%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6-CN&EN.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811827) · 17 pages · DJI RoboMaster (official) · 2019

## Key points

- Size and weight to design around: SM01 is 110.4 x 43.5 x 38.9 mm and 175 g; SM11 is 119.6 x 74.2 x 69.3 mm and 383 g.
- Both models run on 12 V and draw up to 17 W. SM01 reads 1-50 m/s, SM11 reads 1-30 m/s, and both count 1-35 shots per second.
- Speed is an average: two sensors inside the module are triggered in turn and the time gap gives the speed. Fire rate comes from the time between shots.
- Barrel fit: walls must be at least 1 mm thick and the U-shaped groove must face up. The drawing also advises a diameter between 6 and 8 mm for one marked feature; check the drawing to see which.
- Mounting: slide the module on so its inner boss seats in the barrel's U groove, then clamp with an M3 screw through the rear hole. Check that nothing can shift and nothing blocks the sensors.
- Wiring: an aviation connector cable carries CAN and links the module to the power management module. The two connectors on the module are interchangeable.
- LED faults: slow red/blue at power-up means the self-check failed; fast red/blue later means a sensor fault. Both point to a blocked or damaged sensor. Slow green means lost communication, so check the cables.
- The built-in IMU needs a magnetometer calibration: start it from the main control module's menu and turn the module 360 degrees horizontally. It then reports heading at 20 Hz with an error of +/-3 degrees.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Precautions, introduction and parts list (English) |
| 3-4 | Components and connectors |
| 4-6 | Module and barrel dimension drawings |
| 6-7 | Mounting and wiring steps |
| 7-8 | How speed is measured, LED status codes |
| 8-9 | IMU calibration |
| 9 | Specification table |
| 10-16 | Same content in Chinese |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
