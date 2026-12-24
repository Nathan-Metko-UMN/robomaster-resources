# SUSTech ARTINX wheel-legged balancing infantry technical report, RM2024

<!-- source: https://bbs.robomaster.com/article/55220 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Full RM2024 report on ARTINX's wheel-legged balancing infantry: leg design, 17 mm feeder, supercapacitor board, LQR control, auto-aim and a log of failures and fixes. -->

Technical report by team ARTINX (Southern University of Science and Technology) on its first wheel-legged balancing infantry for RMUC 2024, dated April 2024. Covers mechanics, circuits, control, vision and test logs. Its rule arguments apply to the 2023 and 2024 seasons.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/d8c98124159745feb14746465f2929cf/%E5%8D%97%E6%96%B9%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6_ARTINX_%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.pdf) · [Forum post](https://bbs.robomaster.com/article/55220) · 121 pages · ARTINX, Southern University of Science and Technology (SUSTech) · 2024

## Key points

- Robot data: 21.45 kg, 520 x 550 x 500 mm, body height 500-800 mm, preset top speed 2.7 m/s, 20 degree climb. Motors: four HT8115-J9 joints, two LK MF9025-V2 wheels, two GM6020 gimbal, two M3508 friction wheels, one M2006 feeder.
- Joint motor needs: about 6-9 Nm continuous without overheating for a 20 kg robot, high peak torque for jumps, low backlash. HT8115-J9 (20 Nm rated, 33.5 Nm peak) was chosen despite its price; Unitree A1 and Damiao 8006/8009 were also considered.
- The first joint bearing part failed within 2 months: three joint motor failures, loose screws, worn hard stops, rusted bearings. Causes were a one-sided stop, ignored leg inertia and a loose bearing fit. Version 2 uses two-sided stops, a transition fit and gap-filling adhesive.
- Leg geometry: 110 mm joint spacing, 150 mm thigh, 270 mm shank. Putting the shank inside the thigh cut the joint-to-wheel-motor offset to 4 mm, but tests showed most bending comes from the thigh-shank joint, where they now prefer Shanghai Jiao Tong's design.
- The Hemlock 17 mm feeder is split into preload, pre-rotation and rotation layers, with advice to build deep and narrow. Reported result: over 20 Hz, 0.5% jams, 0.5% empty shots, and it can reverse to clear jams. Feeders from seven other schools are reviewed first.
- The supercapacitor board is a four-switch buck-boost with ISG3201 GaN half bridges and an STM32G474. It peaks at about 98.8% efficiency (25 V to 25 V, 5 A), holds power within 1 W and answers steps in about 5 ms. A low-pass filter on the power limit stopped a divergence that had burned hardware.
- Two custom safety boards: an infrared emergency stop that cuts battery power through a 30 A relay, and a bleed circuit for joint motor back-EMF. The bleed uses an LM393 comparator, cement resistors and solid capacitors, because resistors alone left voltage spikes in jumps.
- Control uses a whole-body LQR model (following Shanghai Jiao Tong) plus VMC, checked first in Webots. Slip on projectiles is handled by fusing accelerometer and wheel speed, then adding model-prediction compensation. Lift-off is detected from estimated ground support force.
- At first the six chassis motors could not run together because CAN bandwidth was badly divided. The fix was three joint motors on CAN1, and one joint motor plus both wheel motors on CAN2, aiming for at most 7-8 frames per ms per bus. Floats sent between boards were packed into 16 bits.
- Support force compensation on the outer leg kept roll to 0.06 rad at most in a fast 90 degree turn. Self-righting failed at first from a kneeling pose until the leg-retraction speed PID was retuned. Displacement still overshoots, so it is reset when the wheels stop.
- Auto-aim was rewritten along the lines of the open-source rm_vision, using classic light-bar detection and an EKF. It takes 5-10 ms per 1440 x 1200 image on an Intel NUC 8. A yaw search on reprojection error cut yaw jumps from 5-15 degrees to under 3 degrees.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Why a balancing infantry; history and types |
| 9-12 | Target functions and robot parameters |
| 16-20 | Motor selection and joint motor mounting |
| 20-24 | Leg geometry, bending and frame stiffness |
| 24-34 | Hemlock feeder and comparison with other schools |
| 34-36 | How friction wheels accelerate projectiles |
| 38-40 | Infrared emergency stop and bleed circuit |
| 40-51 | Supercapacitor board, power loop, energy recovery |
| 51-66 | C++ firmware framework and CAN/serial messaging |
| 67-78 | LQR modeling, simulation, slip, jump, self-righting |
| 78-89 | Software test plans and results |
| 89-96 | Auto-aim pipeline, EKF and trajectory solving |
| 96-99 | Power rune detection and prediction |
| 100-103 | Armor plate yaw jitter fix with code |
| 103-105 | Vision code structure and actor messaging |
| 107-108 | Operator UI layout |
| 109-117 | Test curves, version history and problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
