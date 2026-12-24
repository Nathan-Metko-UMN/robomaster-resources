# CoRE Auto Turret 2024: hardware overview and assembly guide (Scramble, Japan)

<!-- source: https://github.com/scramble-robot/CoRE_AutoRobot_2024_general -->
<!-- section: mechanical/sentry -->
<!-- about: Specifications, CAD links and assembly guide for the 2024 CoRE automatic turret from Japan, built with GM6020 and M3508 motors; control code is in two separate repositories. -->

Main information page for the automatic turret that Scramble, a Japanese organization, supplied for its CoRE-1 competition. It gives specifications, a packing list, assembly steps and links to CAD, firmware and sample code. The only code here is an Arduino sketch that sets the damage panel color.

[Repository](https://github.com/scramble-robot/CoRE_AutoRobot_2024_general) · C++ · Scramble (Next Generation Robotics Engineer Support Organization) · 2024 · license: not stated · last change 2025-02-20

## What you need

- 2 axes driven by GM6020 motors (built-in ESC): pitch and yaw
- M3508 motors with C620 ESCs for the launch rollers (quantity not stated)
- 40 mm diameter urethane rollers
- PWM servos for ball stirring and ball feeding
- Intel RealSense D455 camera
- Hokuyo UST-30LX laser range scanner
- Raspberry Pi with MicroSD card, linked to a desktop PC by LAN cable and network switch
- Greenworks 24 V power tool battery
- Arduino Nano on the damage panel, which has its own power bank

## Build and run

1. Undo the two reusable ties holding the upper and lower frames (do not cut them; they are used again later). Separate the frames without letting the upper frame hit the laser scanner.
2. Remove the gimbal transport brackets on both sides (3 screws shown). Loosen 6 reusable ties and take off the magazine connection part, leaving those ties in place for the magazine.
3. Loosen the 4 aluminum frame nuts, join the upper and lower frames, tighten 4 points with the 4 mm hex key and plug in the servo connector.
4. Screw on the stirring mechanism and magazine connection part at 8 points (M5x15) and plug in its servo connector.
5. Fix the stirring spring to the turret with 4 cable ties, heads facing outward from the spring to avoid jams. Assemble the corrugated plastic magazine and fasten it at 14 points with the reusable ties.
6. Attach the automatic referee unit with 2 screws (M5x10).
7. Set up the Raspberry Pi by following the separate repository `CoRE_AutoRobot_2024_raspberrypi`, then test the turret with `CoRE_AutoRobot_2024_sample`.
8. For the damage panel color, uncomment one `LEDColor` line (lines 8-11) in `damagePanelDemo/damagePanelDemo.ino` and flash it to the panel's Arduino Nano. The value labeled Yellow, (0, 128, 128), is teal in RGB order.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scramble-robot/CoRE_AutoRobot_2024_general/blob/main/README.md) | Specifications, CAD links, packing list, assembly steps, belt tension adjustment and panel color setting, in Japanese |
| [`damagePanelDemo/damagePanelDemo.ino`](https://github.com/scramble-robot/CoRE_AutoRobot_2024_general/blob/main/damagePanelDemo/damagePanelDemo.ino) | Arduino sketch that sets the damage panel LED color |
| [`fig/`](https://github.com/scramble-robot/CoRE_AutoRobot_2024_general/tree/main/fig) | 13 files, apparently the pictures used by the README |

## Good to know

- Turret control code is not here. Raspberry Pi firmware is in `CoRE_AutoRobot_2024_raspberrypi` and the sample program is in `CoRE_AutoRobot_2024_sample`, both under the scramble-robot account.
- CAD is linked, not stored here: working state at https://a360.co/43bM4tQ and transport state at https://a360.co/3CP5mL7. The file format is not stated.
- Pitch travels from +30 to -10 degrees through a 1:3 timing belt reduction. Yaw travels +80 to -80 degrees through a 1:2 timing belt reduction.
- Launch rollers run from 0 to 6500 rpm; the upper limit comes from the competition rules. Muzzle speed, spread and fire rate are not given.
- Size is W550 x D670 x H1000 in use and W550 x D650 x H500 for transport. The README gives no unit; the values look like millimeters.
- To tension the belts, loosen the 4 M5 bolts and pull the sheet metal plate that holds the motor. To ship the turret, reverse the assembly steps, unplug the servo connectors and pad the gimbal, network switch, circuits, laser scanner and battery.
- The guide assumes you received the organizer's kit. It has no parts list for building a turret from scratch, no wiring diagram and no machining instructions.
- The assembly steps depend on the pictures to show which screws and ties are meant, so keep the README images open.
- No license is stated. The repository was created in February 2024 and last changed in February 2025.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
