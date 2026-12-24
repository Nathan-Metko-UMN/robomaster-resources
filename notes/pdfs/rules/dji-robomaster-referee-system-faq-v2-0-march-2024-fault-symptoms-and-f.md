# DJI RoboMaster Referee System FAQ V2.0 (March 2024): fault symptoms and fixes

<!-- source: https://bbs.robomaster.com/wiki/8337157/555609 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI FAQ that matches referee system light codes and faults to causes and fixes, module by module, with a video link channel table. -->

DJI's official troubleshooting list for referee system modules, V2.0 dated 2024-03-13, also handed out with the RMUL 2025 self-inspection guide. It predates later seasons, so check light codes, video link channels and rule limits against the current manuals.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/2dc65035885248c79c2f71f40d958926/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%20FAQ%20V2.0%EF%BC%8820240313%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/8337157/555609) · 17 pages · DJI RoboMaster (organizer) · 2024

## Key points

- Armor plate lights: red/blue alternating means it was squeezed at power-up or the sensor is broken; slow purple (about 1 Hz) means no link to the referee main controller; fast purple (5 Hz) means CAN_H is shorted to CAN_L or to ground.
- Dark armor plate with a fast red LED visible through the gap: corrupt firmware, so reflash it. Before any armor update, give every plate a unique ID or unplug the duplicates.
- A slow 42 mm hit can register as 17 mm. Near the minimum detection speed DJI claims over 99% correct recognition for 17 mm and over 95% for 42 mm, so aim for impact speeds in the middle or upper part of the valid range.
- Erratic muzzle speed readings from a steady shooter: clean dust off the speed module's sensors, tighten its mount, then check with a borescope for a fallen optical filter, which needs factory repair.
- Missing speed data usually means two projectiles passed too close together. Keep projectiles clean and limit the fire rate.
- Video link: six channels are open for daily practice (nine in Japan) and red and blue robots share them, so some pairs clash. Follow the channel table and switch off 5372-5842 MHz sources such as Wi-Fi channels 149-165 and 5.8 GHz remotes.
- Status light is green or yellow but there is no picture: set the receiver's virtual network adapter to 192.168.42.105, turn off the firewall, then restart the receiver (USB first, then power), and finally the transmitter.
- If the field interaction module's range drops from over 10 cm once mounted, move high-current wires, supercapacitors, power modules and CAN lines away from above and below it, and do not surround it with large conductors.
- Positioning module yaw stuck at 0: calibrate by turning it two full turns flat on a level surface, until the green light goes from 0.5 Hz to 1 Hz. If yaw is still wrong, look for magnetic interference, including the mounting screws.
- The supercapacitor management module only monitors and cannot cut power. If the capacitors do not power the robot, the fault is in the team's own capacitor module or control circuit.
- Robot stays unpowered and armor hits do nothing: normal in online mode without a server, so switch to offline mode or connect. Constant health loss after match start means an important module is missing or has a wrong ID.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Power management module: power reading error over 5% |
| 4-6 | Armor plate light codes and 42 mm misdetection |
| 6-8 | Speed module: ID clash, calibration, bad or missing readings |
| 9 | Video link channel table by robot ID |
| 9-12 | Video link: lag, no picture, drivers, failed updates |
| 12 | Field interaction module range loss |
| 12-13 | Supercapacitor management module |
| 13-14 | Positioning module calibration and antenna fault |
| 14 | Offline mode, server login and constant health loss |
| 15-16 | Appendix: light effects for every module and state |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
