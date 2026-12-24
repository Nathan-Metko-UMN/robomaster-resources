# SJTU 2022 internal competition: firmware framework guide for the DJI C board

<!-- source: https://github.com/WilliamX1/RM2022-Cypher -->
<!-- section: embedded/frameworks -->
<!-- about: Beginner guide to SJTU's 2022 internal contest firmware for the DJI C board, covering chassis, remote, servo and motor code. -->

A 17-page user guide to the C++ firmware framework given to student teams in Shanghai Jiao Tong University's 2022 internal contest. It covers building, flashing, chassis, remote, servos and motors. The cover wrongly reads "Referee System User Manual", apparently a leftover template.

[Chinese PDF](https://raw.githubusercontent.com/WilliamX1/RM2022-Cypher/main/Document/RoboMaster%202022%E4%BA%91%E6%B1%89%E6%9D%AF%E6%A0%A1%E5%86%85%E8%B5%9B%E7%94%B5%E6%8E%A7%E6%A1%86%E6%9E%B6%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Repo](https://github.com/WilliamX1/RM2022-Cypher) · 17 pages · Shanghai Jiao Tong University (SJTU) · 2022

## Key points

- The framework is a Keil project (RM_Frame_C.uvprojx in the MDK-ARM folder) for the DJI Type C board, flashed by ST-Link. CubeMX is not needed. A color-cycling LED on the board confirms a good flash.
- Students work almost only in the Tasks folder: ChassisTask.cpp for driving, ControlTask.cpp for remote mapping, and UserTask.cpp for their own mechanisms such as claws, ore flippers or climbers.
- Teams must fill in WheelsSpeedCalc, turning forward, sideways and spin velocities into four mecanum wheel speeds. Check units: a code comment says m/s, but page 16 passes the same values through RADpS2RPM. The guide advises doing this first, since basic driving sets a robot's minimum performance.
- Wheel motors use a single speed PID loop. The chassis chapter shows kp = 1 with output capped at 5000, while the later motor example shows kp = 60 capped at 20000. Treat both as examples and raise gains slowly to avoid overshoot.
- Remote inputs come from RemoteControl::rcInfo: two three-position switches, two sticks and a dial, with sticks and dial scaled from -1 to 1. The dial is positive when rolled backward. The sample drive code scales translation by 4.2 and spin by 60.
- UserHandle is called repeatedly at a 1 ms period, so slow algorithms and blocking calls such as HAL_Delay must stay out of it. UserInit runs once at power-up and suits homing moves or motor checks.
- The Servo class supports 180 and 360 degree servos on seven IDs tied to the wiring. Each servo needs a type, ID, power-on angle and min/max angle, then a Handle() call in the loop and SetTargetAngle() to move.
- The Motor class drives M3508 and M2006 motors through C620 and C610 ESCs. Motor IDs 1-8 map to CAN1 and 9-16 to CAN2. Control is either single-loop speed or double-loop angle, chosen at initialization.
- Every servo and motor must also be stopped in the task's stop function, so the remote's emergency-stop position cuts its power. The guide says this is needed to pass inspection.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Opening, building and flashing the project |
| 7 | Chassis task: wheel speed calculation and PID |
| 8-9 | Remote control switches, sticks and dial |
| 10 | User task: main loop and initialization |
| 10-13 | Servos: setup, wiring, motion and power cut |
| 14-15 | Motors: setup, ID table and chassis example |
| 15-16 | Motors: control modes and emergency stop |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
