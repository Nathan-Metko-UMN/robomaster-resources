# RoboMaster 2023 University Series Robot Building Specification Manual V1.0 (DJI, Oct 2022)

<!-- source: https://github.com/IIXIIII/RM_AutoAim -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2023 season robot build rules: size, weight and power limits, design reuse rules, and mounting and wiring requirements for every referee system module. -->

DJI's official build and inspection rules for all robots in the 2023 university events, first release dated 2022-10-26. It covers robot limits, reuse of open-source designs and referee system mounting. It is an old season's V1.0, so check any limit against the current manual before designing to it.

[Chinese PDF](https://raw.githubusercontent.com/IIXIIII/RM_AutoAim/main/RoboMaster%202023%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8C%20V1.0%EF%BC%8820221026%EF%BC%89.pdf) · [Repo](https://github.com/IIXIIII/RM_AutoAim) · 83 pages · DJI RoboMaster Organizing Committee · 2023

## Key points

- Weight limits exclude the referee system: hero and engineer 35 kg, infantry, sentry and dart launcher 25 kg, drone 15 kg, dart 0.22 kg without its trigger device. Ground robots are capped at 265 Wh and 30 V; the drone gets 800 Wh and 48 V.
- Start size / expanded size in mm: hero 800x800x800 / 1200x1200x1200, engineer 600x600x600 / 1200x1200x1000, infantry 600x600x500 / 800x800x800, sentry 700x700x700 / 800x800x800. The drone limit is 1700x1700x800.
- One supercapacitor bank per robot, at most 2000 J nominal and 2200 J measured. Other chassis capacitors may total 10 mF. The capacitor management module (15 A continuous, 30 A peak) sits between the bank and the team's own power control board. Infantry and hero must fit it even without a bank.
- Compressed air: bottle at 20 MPa or less with a 30 MPa rating, a dual-gauge regulator directly on the outlet, and 0.8 MPa maximum working pressure. The bottle must be protected, certified, mounted level or valve-up, and never touch the ground in a rollover.
- Reusing another school's robot design requires at least 1 major redesign (such as wheel type, suspension type or gimbal stacking) or 3 minor ones (such as track or wheelbase changed by over 10%). Swapping carbon fiber for fiberglass or reshaping cutouts does not count.
- Armor plates face the four body axes within 5 degrees (two plates on a balancing infantry). A 60 N upward push on the lower edge may tilt the plate by 2.5 degrees at most. Lower edge height is 60-150 mm for infantry and sentry, 60-200 mm for hero, 60-400 mm for engineer and balancing infantry.
- Power management module: 22-26 V input. Chassis and Gimbal outputs carry 10 A continuous each (30 A for 500 ms), Ammo-Booster 8 A (20 A for 500 ms), 20 A for all three together, Mini PC output 6 A. The case reached about 70 C after 30 minutes at 20 A.
- Chassis power boards must stay separate from gimbal and shooter supplies. Only signal wires of 24 AWG or thinner, carrying 50 mA or less in total, may link them. Swerve steering motors count toward chassis power; balancing leg and momentum wheel motors do not.
- Hero wiring trap: with no 17 mm shooter fitted, the Gimbal output is not powered normally, so the hero's gimbal must be fed from the Chassis output. The 42 mm shooter uses Ammo-Booster.
- Keep-out zones: no shielding material within a 70 mm hemisphere of the main controller antenna, no large magnetic parts within a 50 mm diameter around the speed module logo, no motors within 60 mm of the video transmitter, and 100 mm between the positioning module and motors.
- Three ways to mount the 17 mm speed module are described: long barrel, machined adapter block, or short barrel. The short barrel may enter the module by 23 mm at most and should be about 21 mm in outer diameter, since a loose fit increases spread.
- Drone: fully enclosed propeller guard that survives a 1.2 m/s wall impact and a 42 mm projectile at 12 m/s, a rigid safety pole 350 mm above the propeller plane, and an emergency motor stop on the remote.

## Where to look

| Pages | Topic |
|---|---|
| 10-11 | Batteries, supercapacitor energy and compressed air limits |
| 11-13 | Remote controllers, radio, lasers and lights |
| 13-15 | Appearance, logos and shooter rules |
| 15-16 | Custom controller limits |
| 16-19 | Redesign rules for commercial and open-source robots |
| 19-23 | Hero, engineer, infantry and balancing infantry limits |
| 23-26 | Drone and sentry limits |
| 26-32 | Dart, dart launcher and radar station |
| 33-35 | Referee system modules and quantity per robot |
| 35-42 | Main controller and power management module, wiring and current limits |
| 43-56 | Light bar and armor plate mounting, clearances, ID setup |
| 56-63 | Speed module mounting and barrel dimensions |
| 63-70 | Field interaction, video link and positioning modules |
| 70-73 | 17 mm fluorescent projectile charger and homemade UV board |
| 73-75 | Supercapacitor management module and inspection test |
| 76-82 | Adapter block drawing and armor sticker drawings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
