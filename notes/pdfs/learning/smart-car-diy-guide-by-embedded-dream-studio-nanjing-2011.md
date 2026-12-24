# Smart Car DIY Guide, by Embedded Dream Studio (Nanjing), 2011

<!-- source: https://bbs.robomaster.com/article/2191 -->
<!-- section: learning/robotics-courses -->
<!-- about: A 2011 beginner's guide to small wheeled robots: wheel layouts, DC motors, H-bridges, PWM frequency, batteries, speed feedback and project planning. -->

Long hobbyist article on designing small autonomous wheeled cars, written by a Nanjing embedded studio in October 2011 and later shared with RoboMaster teams. It is not about a RoboMaster robot, and some of its parts are dated, but the drive and motor basics still hold.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201602/22/144522zgz4bamqtrqqgagf.attach/%E6%99%BA%E8%83%BD%E5%B0%8F%E8%BD%A6DIY%E5%85%A8%E6%94%BB%E7%95%A5.pdf) · [Forum post](https://bbs.robomaster.com/article/2191) · 75 pages

## Key points

- Compares 17 wheel layouts from an autonomous mobile robots textbook on stability, mobility and controllability. The author's main lesson is that more agile layouts are usually harder to control.
- Four independently steered, driven wheels (swerve) are rated best overall: strong on all three measures and usable for dead reckoning. They change direction a little slower than omni or mecanum layouts because the wheels must steer first.
- Three-omni and four-mecanum chassis move in any direction but track poorly on uneven floors. The author says they need an outside position reference to be controlled well.
- Four fixed driven wheels turn by skidding. That wastes motor power, wears tires and makes odometry unreliable; without suspension, one wheel can also lift off the ground.
- H-bridge loss at 2 A, by the author's estimate: about 0.76 W for Si2301/2302 MOSFETs, 2 W for D772/D882 transistors and 9.8 W for an L298. A high voltage drop also weakens motor starts.
- PWM frequency should follow the motor's time constant L/R. The author wants on-time of at least 3 time constants, even at 20% duty. For a 130-size motor (4.3 ohm, 1.3 mH, about 0.3 ms) that means 222 Hz at most, and 125 Hz was used.
- In the author's test with equal supply, load and duty, 125 Hz spun the motor faster than 600 Hz. This applies to small brushed motors, not to the brushless motors with ESCs common on RoboMaster robots.
- Bipolar PWM keeps a motor vibrating slightly at rest, which beats static friction and gives fast starts and smooth low speed. The cost is near full-speed current even when stopped.
- For speed feedback, the author suggests two loops: back-EMF sensing inside for fast response, and a wheel encoder outside for accuracy and distance.
- Project advice: decide the one thing you want to learn, buy or outsource the rest, and finish a detailed design before building. One student project failed because it got stuck on driving straight instead of its real goal.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Wheel types: standard, caster, omni/mecanum, ball |
| 9-20 | Wheel layouts 1-17 with photos |
| 20-22 | Four-wheel skid-steer chassis and their limits |
| 22-29 | Stability, mobility and controllability compared |
| 30-33 | Servos as drive motors |
| 33-37 | Stepper motors |
| 37-42 | Brushed, coreless and brushless DC motors |
| 42-47 | DC motor specifications and power formulas |
| 47-51 | H-bridge circuits and losses |
| 51-54 | Choosing PWM frequency |
| 54-56 | Bipolar PWM |
| 56-58 | Batteries |
| 58-61 | Speed feedback and back-EMF sensing |
| 62-72 | Setting goals and choosing a design |
| 73-74 | Carrying out a learning project |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
