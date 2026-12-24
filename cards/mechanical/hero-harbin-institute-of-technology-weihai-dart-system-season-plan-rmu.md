# HERO (Harbin Institute of Technology, Weihai) dart system season plan, RMUT 2022

<!-- source: https://bbs.robomaster.com/article/8741 -->
<!-- section: mechanical/dart -->
<!-- about: Season plan for a friction-wheel dart launcher with a wooden carrier board and a camera-guided carbon tube dart, with electronics, schedule and budget. -->

A 10-page plan by team HERO of Harbin Institute of Technology (Weihai) for a dart launcher and a camera-guided dart, posted December 2021 for the 2022 season. It is a plan only: no CAD, worked calculations or test results. It relies on the 2022 dart rules, so check the current ones first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/193722otntqi2ri24a49ag.attach/哈尔滨工业大学（威海）%2BHERO%2B飞镖打靶%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/8741) · 10 pages · HERO, Harbin Institute of Technology (Weihai) · 2022

## Key points

- Launcher: multi-stage friction wheels, chosen for low cost, precise control and simple structure. The wheels grip a wooden carrier board that holds the dart, instead of rubbing on the dart itself as many teams do.
- An air cylinder with two end positions drives a linkage that opens and closes the friction wheel pair, so the board and dart can slide back and forth on the center rail between the four shots.
- Known risk: because the wheels move, they can shift out of alignment under compression. The team still had to find by testing a compression that gives enough launch speed.
- Their calculation showed too little friction between wheel and board to reach base-hitting speed. The fix was an extra air cylinder that gives an initial push, leaving the friction wheels to set the final speed.
- Aiming: the rear of the upper frame sits on a crossed roller bearing, and motor-driven ball screws on both sides raise the front for pitch. Another motor-driven ball screw with linear rails moves it sideways.
- Reloading: a motor rotates the stored darts like fan blades, while single- and twin-rod air cylinders grip and release them. The team calls this the main thing to design and test, since four darts must fire within one minute.
- Dart body: a smooth carbon fiber tube with no tail fins or wings, for strength and easy handling. A nose camera gives feedback, and micro servos in the tail steer through a linkage, similar to a vectored nozzle; a ducted fan is also listed.
- Dart electronics: an IMX6ULL Linux core board (800 MHz, 512 MB RAM) runs vision and flight control. A custom baseboard holds power, an ICM20602 IMU and an STM32F0 for servos and fan. Loose connectors are a listed risk.
- Guidance: a monochrome global-shutter USB camera (110 degree view) with a narrow-band green filter finds the green guide light. Launch angle and speed set a near-parabola toward a fixed target, and vision makes small course corrections. PID control is planned for the actuators.
- The plan warns that near-weightless flight makes the usual IMU filters unsuitable, so attitude estimation needs new work. Flight control was to be tested with a wind tunnel plus simulation, and vision on real hardware.
- Budget: totals of 5000, 2000 and 1600 (no currency given, presumably RMB) for mechanical, hardware and vision, covering the launcher and 8 darts, against 10000 of school funding. Staffing is one person each for mechanical, embedded control, hardware and vision.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis and overall concept, including radar station support |
| 3-4 | Launcher, aiming, reloading and dart body design |
| 4-6 | Dart electronics, block diagram, board risks and sensor choice |
| 6 | Software, guidance and filtering approach |
| 6-7 | Test plan |
| 7 | Schedule from October 2021 to July |
| 7-8 | Staffing and team building |
| 8-9 | Budget and funding |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
