# Northeast Forestry University Ares: 2023 infantry technical report (omni, mecanum, balancing)

<!-- source: https://bbs.robomaster.com/article/9464 -->
<!-- section: mechanical/infantry -->
<!-- about: 2023 infantry report covering omni, mecanum and wheel-legged robots: shooter, supercapacitors, LQR balance control, power limiting, power rune fitting and match failures. -->

Technical report by the Ares team of Northeast Forestry University on its RMUC 2023 infantry robots: mecanum, omni and wheel-legged balancing. Covers mechanics, circuits, control, vision, tests and a post-season review. Power limits, power rune and field details follow 2023 rules, so check current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/18/203255pcohojol9kc89vhx.attach/东北林业大学%2BAres%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9464) · 70 pages · Ares, Northeast Forestry University · 2023

## Key points

- Three chassis share one gimbal, shooter, supercapacitor and vision design. The regular infantry weighs 18.2 kg and the balancing one 16.4 kg; both store 1800 J in capacitors and pitch from +41 to -30 degrees.
- Shooter: side tangential feed, U-groove bearings to locate the projectile, plus gold-plated battery spring contacts to stop sideways play. The team claims 100% hits on a small armor plate at 10 m even after 20,000 projectiles.
- Ramp jump rollovers were traced to a forward center of mass, closely spaced guide wheels and the self-adapting suspension tilting on one-wheel landings. Guide wheels at all four corners ended the mecanum rollovers.
- Balancing control: a 6-state, 2-output LQR for pitch, with yaw as an outer loop, roll PD plus a turning-force feedforward, and a leg-synchronizing loop against leg splitting. The A, B, Q and R matrices are printed.
- The leg Jacobian was too heavy for an STM32F407, so it was solved in MATLAB for leg lengths of 0.15-0.25 m and +/-15 degrees, then fitted with four fifth-order polynomials.
- Leg joint motors changed from Haitai 03 to Unitree GO-M8010-6 (printed as go-M8100-6) to Unitree A1 (33.5 N·m) for more torque. Back-EMF spikes had damaged motors, so they designed a comparator and MOSFET board to dump the energy.
- Slip on loose projectiles is handled by a Kalman filter that takes accelerometer data as input and wheel speed as measurement. The output lags slightly but removes the spikes.
- Two supercapacitor boards: series (STM32G431 + LT3790), simple to control but with a high dead-zone voltage, and parallel bidirectional (AT32F415 + SC8802), cheaper parts but harder power control. The parallel one is shown only in 1 A and 2 A charge tests.
- Chassis power limiting predicts motor input power from torque and speed, then solves a quadratic for a current scale factor. With a 50 W limit, the measured peak was about 47 W.
- Large power rune: fitting angular speed was too noisy, so they fit the integrated angle over time instead. It needs about 3 s of sampling; the best match result was 38 rings, but tuning at nationals suffered from the environment.
- Admitted failures: the balancing robot never did a ramp jump or step jump in matches. It tipped over several times, burned a power distribution board and lost power to a loose battery; loose screws inside a 9025 wheel motor burned it out.
- Main lesson: reusing the heavy old gimbal on new chassis hurt mobility and center of mass, so design the robot as a whole. The old magazine held only 260-280 projectiles and cost 10-20 s per mid-match reload.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Chassis choices, other teams' designs, 2023 rule analysis |
| 7-10 | Weights, sizes, motors and sensors |
| 11-14 | Mecanum and omni frames, wheel modules, suspension |
| 14-16 | Shooter, new gimbal, speed module mount |
| 16-17 | Balancing infantry frame and legs |
| 17-23 | Series and parallel supercapacitor circuits |
| 24-26 | Wiring diagrams and back-EMF absorber |
| 26-33 | Balancing model, LQR, roll, leg length, yaw, VMC |
| 34-38 | Leg length compensation and slip detection |
| 38-41 | Current filtering and chassis power control |
| 41-43 | Gimbal control: cascaded PID versus LQR |
| 44-50 | Vision simulation tools |
| 50-57 | Detection, pose solving, motion prediction, power rune fitting |
| 58-62 | Operator UI and test records |
| 62-65 | Version history and problem log |
| 67-69 | Match performance and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
