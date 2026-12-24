# University of Hong Kong wheel-legged balancing infantry: mechanical and control notes (2024)

<!-- source: https://github.com/jeffrey070318/infantry_balance_test -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Motor comparison, control scheme and tuning order from the University of Hong Kong's 19.2 kg wheel-legged balancing infantry, 2024 season. -->

A 4-page experience report by the developer of the University of Hong Kong's 2024 wheel-legged balancing infantry, built from scratch after the team was re-formed. It covers motor choice, leg design, the control scheme and a tuning order. Motor prices and power limits may have changed since.

[Chinese PDF](https://raw.githubusercontent.com/jeffrey070318/infantry_balance_test/main/%E9%87%8D%E8%A6%81%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/%E9%A6%99%E6%B8%AF%E5%A4%A7%E5%AD%A6%E8%BD%AE%E8%85%BF%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E6%9C%BA%E6%A2%B0%26%E7%94%B5%E6%8E%A7%E8%A7%A3%E5%86%B3%E6%96%B9%E6%A1%88%E6%A6%82%E6%8B%AC.pdf) · [Repo](https://github.com/jeffrey070318/infantry_balance_test) · 4 pages · University of Hong Kong · 2024

## Key points

- Final robot: 19.2 kg in match trim, leg length 110-330 mm, 4 m/s top speed on flat ground, 190 mm maximum jump height.
- Joint motors: the team used HT04 to copy Harbin Engineering University's five-bar leg, which the wider Damiao 8009 would not fit. They advise new teams against HT04: heavy communication load, high price, costly repairs. Both motors need a CNC part and bearing to support the output shaft.
- Unitree A1 joint motors overheat and fall short of their rated figures, in the author's view, but their strong built-in bearing removes the need for extra shaft support.
- Wheel motors: they began with the LK MF9025, which can run short of torque on slopes with 180 mm wheels, and finished on the Benmo M1505B. It has enough torque and speed, comes with a rubber tire and mounts with six screws. Avoid the A version: about 2.2 m/s at most, too slow for ramp jumps.
- The wheel motor swap raised the wheel assembly from about 900 g (9025, plates, air-filled tire) to 1500 g, with no clear loss of control. The robot still cleared a 15 cm step.
- Check motor screw length. Screws that were too long broke through the weak base of the threaded holes and locked up a motor; replacing just the housing cost 450 RMB.
- Air-filled tires kept the body steadier than rubber ones over obstacles and loose projectiles on the same robot. Visible outward lean of the wheels did not hurt control. Leg link lengths need not copy another school's, provided normal motion never reaches a singular position.
- Control runs on a DJI C board: LQR based on Shanghai Jiao Tong University's work plus VMC (virtual model control) from Harbin Engineering University. A second-order Kalman filter fuses acceleration and wheel speed to handle slip.
- Fall recovery: past a pitch threshold the robot drops to its lowest stance, steadies, then stands again. The author admits it is slow and often triggers by mistake, and sees MPC as the real fix.
- Tuning order: Matlab model, clean sensor values, lowest stance with wheel signs, standing PD at fixed leg length, anti-split PD, variable-length LQR, roll PD, then slip detection and power limit. Add one feature at a time.
- When signs disagreed with the model, the author took absolute values of the LQR gain matrix K and set each loop's sign by test, starting with pitch angle alone.
- An off-center mass made the robot drift about 20 cm toward the heavy side at 18 cm leg length. A position offset did not help and sometimes made control worse; counterweights reduced it. Center the mass during CAD design.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Robot specifications |
| 1-2 | Joint motor comparison |
| 2 | Wheel motor comparison; tires, wheel lean and leg link lengths |
| 3 | Screw length warning; control scheme, slip and fall handling |
| 3-4 | Step-by-step tuning order |
| 4 | Drift from off-center mass and debugging advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
