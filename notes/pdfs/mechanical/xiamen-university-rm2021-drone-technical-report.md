# Xiamen University RM2021 Drone Technical Report

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: mechanical/drone -->
<!-- about: Xiamen University's 2021 drone report: three propeller guard designs, net materials tried, a gimbal motor upgrade and a priced parts list. -->

Short technical report by Xiamen University's drone group for the 2021 season. It covers a gimbal rework and three generations of propeller guard on an airframe kept from the year before. It relies on 2021 rules, so check guard and firing rules against the current manual.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TechnicalReports/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RM2021%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E7%A9%BA%E4%B8%AD.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 7 pages · Xiamen University · 2021

## Key points

- Rules drove the work: 2021 added a propeller guard requirement, and takeoff was free while firing cost a lot of gold. The team therefore built two gimbals, one with a barrel and one without, to swap by match plan.
- The old gimbal's 3510 motor lacked the torque to move the camera and barrel, so they moved to the 6020. It is much heavier and has a different hole pattern, so the mounts and center of mass had to be redone.
- The quick-swap mount has two layers, one fixed to the airframe and one to the gimbal, joined by screws. A raised feature on the airframe side sets the orientation.
- Guard version 1 protected each propeller separately, with supports rising from under the motor mounts and a fishing line net. The curved lower part of the support blocked the propeller, so it was dropped.
- Guard version 2 used a round frame on vertical supports. It was a tight fit because of engraving machine accuracy, and thin parts made it weak. The fatal flaw was that the battery could not be installed with the guards on.
- Version 3 wraps the whole drone in one large net on an outer carbon tube frame. Aluminum tube was strong enough but too heavy. The frame survived repeated tests, though the team still calls it fragile.
- Net materials rejected: fishing line (stretches too much), cotton thread (loose ends can wrap the propeller and ruin the motor), nylon net (loose ends, too thick), cat net (heavy, too dense for airflow), iron wire (too soft).
- The final choice was fishing net, which is light and tough and protects well once pulled tight.
- The team advises the next generation to go back to one guard per propeller, because the single large net is slow to fit and remove and makes repairs hard.
- SolidWorks analysis showed no harmful deformation of the outer frame under even load. The team admits the real net loads it unevenly.
- The parts list states a total of 23,731 (no currency given), but its printed rows add up to only 12,835 and show no quantities, so do not budget from the total. Large entries are the TB47D battery at 5,436 and the N3 flight controller at 2,099.
- Listed motors: 6020 for gimbal yaw, 3508 with C620 ESC for pitch, Snail for the friction wheels, and 2006 with C610 ESC for the feeder wheel.
- Code and circuits get almost no detail: the airframe was inherited, and the report says infantry and hero code can be reused with small changes.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Requirements and gimbal motor change |
| 3 | Barrel-free gimbal and quick-swap mount |
| 4 | Propeller guard versions 1 and 2 |
| 5 | Version 2 faults, version 3 and net material choice |
| 6 | Code, circuits, frame analysis and operation |
| 6-7 | Parts list with prices |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
