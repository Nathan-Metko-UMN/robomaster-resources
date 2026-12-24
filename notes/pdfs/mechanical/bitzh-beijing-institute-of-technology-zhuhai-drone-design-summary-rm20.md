# BITZH (Beijing Institute of Technology, Zhuhai) drone design summary, RM2021

<!-- source: https://bbs.robomaster.com/article/8566 -->
<!-- section: mechanical/drone -->
<!-- about: Design reasoning for a 2021 RMUC drone: 48 V battery setup, motors, propeller guard, gimbal, indoor hover and shooter power supply. -->

An 8-page design rationale for the RM2021 drone from the team at Beijing Institute of Technology, Zhuhai, covering rules, power, frame, gimbal, positioning and shooter supply. It gives reasoning rather than test data, and follows 2021 rules and parts, so check both against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/31/225556na4kwxok4uzwa8xa.attach/2021%E5%8C%97%E7%90%86%E7%8F%A0%E9%AB%98%E5%B7%A8%E6%AF%85%E6%81%92%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%AE%BE%E8%AE%A1%E6%B1%87%E6%80%BB.pdf) · [Forum post](https://bbs.robomaster.com/article/8566) · 8 pages · Beijing Institute of Technology, Zhuhai (BITZH), Gaoju Yiheng team · 2021

## Key points

- Role: 2021 rules charged 300 gold per air support call but did not limit takeoff. The team therefore planned to hover all match as a movable overhead camera for the gimbal operator, and set three goals: long flight time, stable hover, fast fire.
- Battery: six TB47S packs, three in parallel per group and two groups in series, form a nominal 48 V supply (52.2 V full). The team judged the discharge rating sufficient for a 15 kg drone by comparison with the DJI M600.
- Propulsion: Hobbywing X6 agricultural drone motors with 23-inch 2388 propellers, rated 3-5 kg per axis against 3.75 kg needed to hover at 15 kg. DJI motors were found more efficient but were over budget.
- Flight time: the ideal calculation gives 20 minutes of hover, ignoring propeller guard losses. The team expected far less in reality, but even 10 minutes would cover a 7-minute match. No measured flight time is given in the text.
- Weight saving: they dropped the power distribution board and soldered batteries and motors directly, giving up easy disassembly. The frame is the common center plate, tube clamp and carbon tube arm layout.
- Propeller guard: a five-spoke full enclosure inspired by the DJI Mavic guard keeps 42 mm projectiles out. Their advice is to stretch the net tight and make its supports stiff enough not to touch the propellers, rather than add many ribs.
- Gimbal: a light hanging design with each axis's center of mass near its motor axis. A BMI088 IMU and STM32F103C8T6 share one board, fixed to the pitch plate with 3M damping tape, and send angles over CAN to an STM32F407VET6 main board.
- Hover control: DJI N3 flight controller with the DJI Guidance module (stereo cameras plus ultrasonic height), since GPS does not work indoors. They skipped optical flow because they had heard it was error-prone, not because of their own tests.
- 24 V supply: tapping half the battery stack would drain that half faster and shorten flight. They step down the full 48 V with LM5116 buck converters, two in parallel because the worst-case load can exceed the 10 A of one.
- Load figures: two GM6020 gimbal motors stall at about 3.5 A each, so 7 A together, before adding friction wheels, Guidance and the referee system.
- Shooter: firing 500 projectiles in 30 s needs 17 per second, but a 3 s motor self-check pushes the target to about 20 per second. Muzzle speed in the load case is 28 m/s.
- Friction wheels: Snail 2305 motors with 430R ESCs have no speed feedback, so a steady voltage matters. A separate LM5116 supply at about 17 V, near the ESC's 17.4 V limit, isolates them from 24 V load swings.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer and contents |
| 3 | 2021 rule analysis and the drone's role |
| 4-5 | Battery, motor and propeller choice, hover time estimate |
| 5 | Frame, propeller guard and gimbal principles |
| 6 | Gimbal IMU and electronics; indoor positioning |
| 7 | Flight controller, fire rate, 24 V supply design |
| 8 | Parallel buck converters, friction wheel supply, control boards |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
