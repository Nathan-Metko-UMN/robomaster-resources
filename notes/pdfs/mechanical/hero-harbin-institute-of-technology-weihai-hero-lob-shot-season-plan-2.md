# HERO (Harbin Institute of Technology, Weihai): Hero Lob Shot Season Plan, 2022

<!-- source: https://bbs.robomaster.com/article/8741 -->
<!-- section: mechanical/hero -->
<!-- about: 2022 season plan from HERO (HIT Weihai) for a lob-shooting hero: spread causes, friction wheel test rig, gimbal, suspension, electronics and aiming camera. -->

Season plan by team HERO of Harbin Institute of Technology, Weihai, for the 2022 hero lob shot event, dated December 2021. It covers mechanics, electronics, software, vision and testing. It is a plan with no test results, and its distance estimate uses the 2021 field model because the 2022 one was not out yet.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/193723x3k5byuyhhznuqbn.attach/哈尔滨工业大学（威海）%2BHERO%2B英雄吊射%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/8741) · 16 pages · HERO, Harbin Institute of Technology, Weihai · 2022

## Key points

- Range is not the problem: the team roughly measured over 20 m from sniper point to base on the 2021 field model, and estimates 16 m/s at 45 degrees reaches 26 m if minor effects are ignored. Trajectory consistency is the real target.
- They split spread into three causes: how the projectile is held before firing, how it is accelerated, and whether it touches the speed-measuring barrel afterwards, possibly because recoil shakes the gimbal. They start with friction wheel changes as the low-risk route.
- Test rig idea: imitate only the shooter end and use one thick plate with several rotated sets of motor holes, each at a different wheel spacing. This avoids cutting a new plate for every projectile compression value. Four friction wheel types were planned.
- Test habit worth copying: log every projectile fired on each wheel set, including misses, so wear can later be related to shot count.
- Yaw uses a GM6020 motor with a 1:1 5M-420 timing belt and a crossed roller bearing. Small bearings start stiffly, so they removed the grease. The slip ring must be cut to fit, which may hurt its performance.
- Admitted yaw flaw: bolts pass through aluminum spacer tubes, which twist easily when tightened, and the lock nuts inside the tubes are hard to fit.
- Pitch uses a GM6020 set to the rear through a parallelogram linkage to balance the gimbal. The end of the feed path is tilted upward, because a steep barrel angle otherwise adds drag at the outlet and causes jams.
- Chassis suspension links the front and rear wheels on each side through a slider with 40-60 travel (unit not given), using 5M timing belts, gears and racks. The goal is less gimbal shake on the bumpy road.
- Electronics: STM32F105 chassis board, STM32F334 buck-boost supercapacitor controller, ten 50 F cells in series with overvoltage protection, and INA240 current sensing on 2 milliohm shunts. A separate ICM20602 IMU board reports over CAN.
- Past problem: with the friction wheels on, attitude estimates drifted badly. Slight wheel eccentricity caused a beat vibration, and they suspect a filter cutoff that did not match the sampling rate. Madgwick and Kalman filters performed about the same.
- Lob mode fuses IMU and motor encoder data and is tuned for precision; ADRC control was to be tried. The team says this mode raised long-range hit rates against buildings in earlier seasons.
- Vision plan: a telephoto camera that does not move with pitch finds light bars, then a neural network checks the armor number. Settings: aperture wide open, maximum analog gain, binary threshold near 220-230. Impact points would be found from sudden speed changes of the projectile.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Rule analysis, weight goals and linked suspension |
| 6 | Causes of lob shot spread |
| 6-8 | Yaw, feed path and pitch design |
| 8-10 | Chassis, supercapacitor and gimbal electronics |
| 10 | Current sensor and IMU choice |
| 10-11 | Software plan and IMU drift problem |
| 11 | Vision aiming and impact feedback |
| 11-13 | Test plan and friction wheel test rig |
| 13 | Schedule and staffing |
| 14-15 | Team building, budget and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
