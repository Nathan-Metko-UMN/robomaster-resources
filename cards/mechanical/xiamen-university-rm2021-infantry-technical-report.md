# Xiamen University RM2021 Infantry Technical Report

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: mechanical/infantry -->
<!-- about: Xiamen University's 2021 report on a low-cost, plate-built mecanum infantry, with feeder design, barrel heat control, operator UI and priced parts lists. -->

Short technical report by Xiamen University's infantry group on its RM2021 mecanum infantry, in single-barrel and double-barrel versions. It covers mechanics, control logic, operator UI and a priced parts list. It dates from 2021, so check barrel heat and other limits against current rules.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TechnicalReports/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RM2021%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E6%AD%A5%E5%85%B5.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 11 pages · Xiamen University · 2021

## Key points

- Most members had no competition experience, so the goal was a robot that is easy to build, reliable and easy to service. The plan was two single-barrel robots for defense and support, and one double-barrel robot to attack the outpost and base.
- The team lacked tools for precise aluminum profile work, so it designed around fiberglass and carbon fiber plate. Mortise-and-tenon joints between plates cut complexity and add strength.
- Wheel modules use a conventional hinge design with extra-wide hinges to reduce wobble, plus a double-layer chassis for strength. Wheels attach directly to the motors through flanges, which the team says proved strong enough in testing.
- The gimbal turns on a low-cost dining-table (lazy Susan) bearing. A rocker linkage drives pitch, so the motor sits mid-gimbal; this lowers inertia and center of gravity and frees space for the friction wheels. The yaw shaft is built from plates and houses the slip ring.
- The single-layer feeder wheel has 8 teeth made of bearings, with more bearings on the guard at the feed entrance. The team reports no jams with the final version in testing or matches.
- The feeder stops automatically when 17 mm barrel heat is within 10 of the limit. As a second layer, it also stops if the referee system reports overheat damage.
- The robot reads its RFID status from the referee system and raises the feeder speed when it has a buff, while staying under the heat limit.
- The custom UI draws aiming lines and shows labels for auto-aim, friction wheels, self-destruct mode, gimbal lock and spinning. A label takes the team color when its mode is on and turns white when off, so operators do not lose track.
- The software section outlines PID self-tuning with a genetic algorithm, and attitude estimation with a cross-product complementary filter that uses the accelerometer to correct gyro drift. The extracted text gives no gains, code or tuning results.
- Listed cost is 17,601 for the single-barrel robot and 19,615 for the double-barrel (currency not printed, presumably RMB). The difference is extra friction wheels, 3508 motors, C620 ESCs and feeder bearings. Avoiding custom CNC parts kept cost down.
- In the single-barrel list, the largest line is the Intel NUC at 2,999. Next come the mecanum wheels and the chassis 3508 motors at 1,996 each, chassis C620 ESCs at 1,596, the TB47D battery at 1,359 and the camera at 1,280.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Requirements, plate structure, wheel modules |
| 4 | Gimbal bearing, pitch linkage, yaw shaft |
| 6 | Feeder wheel design |
| 7 | Program logic diagrams, genetic-algorithm PID tuning |
| 8 | Attitude estimation filter |
| 9-10 | Suspension analysis at 10x gravity, operator UI, barrel heat control |
| 10-11 | Parts list and cost, single-barrel infantry |
| 11 | Parts list and cost, double-barrel infantry |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
