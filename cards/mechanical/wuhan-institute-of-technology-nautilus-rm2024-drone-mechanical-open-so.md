# Wuhan Institute of Technology Nautilus: RM2024 drone mechanical open-source document

<!-- source: https://bbs.robomaster.com/article/9684 -->
<!-- section: mechanical/drone -->
<!-- about: RM2024 drone design from Wuhan Institute of Technology: 15 kg X-frame, 1100-round magazine, two-axis gimbal, flight times, hit rates and lessons from gimbal shake. -->

Design write-up of the RM2024 drone by team Nautilus, Wuhan Institute of Technology. It covers frame, propeller guard, magazine, gimbal, flight controller choice, tests and a frank review. Its match tactics rely on 2024 rules, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202407/21/000139crx7rn7m9frrfsln.attach/%E6%AD%A6%E6%B1%89%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A6%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9684) · 21 pages · Nautilus, Wuhan Institute of Technology · 2024

## Key points

- Size and mass: 15.15 kg at inspection, 1420 x 1420 x 720 mm. The X-shaped frame uses 4 mm carbon fiber plates above and below, inverted motors, and purchased CNC arms held by 6 holes each and tilted 3 degrees for roll stability.
- Propulsion is four Hobbywing X6 Plus units, each rated at 11.8 kg maximum thrust. The team calculates a thrust-to-weight ratio of 2.57 at about 18.4 kg with 1000 projectiles loaded.
- Four TB47S or TB48S batteries form a 12S pack. At about 48 A total draw, fully loaded flight lasted up to 11 min on TB47S and 14 min on TB48S, matching the calculation. The printed TB48S formula has a decimal slip (1.14 Ah should be 11.4 Ah).
- The one-piece propeller guard is built from 1400 mm carbon tubes and weighs 2.3 kg with its net. Net tension matters: too tight bends the frame, too loose protects poorly.
- The 120 x 150 x 200 mm magazine holds about 1100 projectiles. An M2006 drives a 9-slot feeder wheel that pushes with bearings on countersunk bolts, chosen as stronger than 3D-printed and lighter than aluminum. It reaches 18 Hz with almost no missed shots.
- The two-axis gimbal is direct drive: a 6020 on yaw (180 degrees left and right) and a DM4310 on pitch (15 up, 60 down). Two M3508 friction wheel motors were chosen over Snail motors: heavier, but steadier under PID control. Muzzle speed varied by 0.7 m/s (page 14) or about 1 m/s either way (page 17).
- Jams were fixed in three places: threadlocker and PID tuning at the feeder wheel coupling, PTFE tape at the corners of the fiberglass plate ammo channel, and PTFE foam pads that hold projectiles lightly before the friction wheels.
- Measured hit rate in flight on a small armor plate was about 20% at 5 m, 12% at 7 m and 8% at 10 m (the spec table on page 6 says 10% at 10 m). Outdoor sweeping fire at 10 m managed only about 5%, so the team concentrated on closer targets.
- The MTF-01 optical flow sensor failed on the arena floor, tiles, reflective surfaces and in dim light, and bad data could crash the drone. They flew matches manually in altitude-hold mode, on a CUAV X7+ with ArduPilot.
- Main regret: the gimbal was too weak and shook hard at high fire rates. Late testing and too few people left no time to redesign it, which hurt the trajectory and led them to drop auto-aim.
- Transport vibration loosened bolts, so key bolts later got threadlocker. The team also advises keeping debris out of the magazine and giving operators more training time.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Match role and tactics under 2024 rules |
| 6 | Core specifications and motor list |
| 6-8 | Frame, arms, layout sizing and center of gravity |
| 8-10 | Propulsion, thrust-to-weight and flight time |
| 10-11 | One-piece propeller guard |
| 11-12 | Magazine and feeder wheel |
| 12-14 | Two-axis gimbal, ammo channel and shooter |
| 14-15 | Wiring and power diagram, flight controller choice |
| 16-17 | Flight controller setup, learning links, optical flow |
| 17-18 | Hit-rate tests and jam fixes |
| 19-20 | Match review and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
