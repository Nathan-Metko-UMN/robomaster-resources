# SJTU RM2022 intramural contest: second embedded control training slides

<!-- source: https://github.com/WilliamX1/RM2022-Cypher -->
<!-- section: team-admin/training -->
<!-- about: SJTU beginner slides on a Keil C++ robot framework, DJI motor and C board wiring, debugging with Keil and printf, and electrical safety. -->

58-slide beginner training deck from Shanghai Jiao Tong University for its RM2022 intramural contest, dated 2022-01-13. It covers a Keil C++ starter framework, the DJI electrical parts handed out, debugging and safety. Many slides rely on screenshots with little text.

[Chinese PDF](https://raw.githubusercontent.com/WilliamX1/RM2022-Cypher/main/Document/%E6%A0%A1%E5%86%85%E8%B5%9B%E7%94%B5%E6%8E%A7%E7%AC%AC%E4%BA%8C%E6%AC%A1%E5%9F%B9%E8%AE%AD.pdf) · [Repo](https://github.com/WilliamX1/RM2022-Cypher) · 58 pages · Shanghai Jiao Tong University · 2022

## Key points

- The starter framework splits code into Tasks (what the robot does) and Devices (classes for motor, servo and remote receiver). The base file Device.cpp holds main and some interrupts and normally stays untouched.
- Data flow is simple: the control task reads the remote and passes targets to other tasks; the chassis task turns them into four wheel speeds and drives the motors through the motor class. Each task initializes once, then loops.
- The motor class covers DJI 3508 and 2006 motors and includes a dual-loop PID setup. The servo class targets common 180-degree servos and can be adapted to other types with small edits.
- Suggested order of work for trainees: finish the chassis task, add a dual-loop 2006, add a servo, write a test control task on an official robot, extend device classes, write the final tasks, then tune parameters.
- Wiring the ST-Link: follow the pin order printed on its case, and skip the 3.3 V wire if a battery already powers the board. Connecting GND to 3.3 V or 5 V can destroy the board or the programmer.
- The center board has four GH1.25 CAN ports, four XT30 outputs for ESCs, one XT60 input and an 8-pin port for the main controller. Its top copper carries 24 V, so keep the board edges away from aluminum.
- Batteries can shake out of their holder, so secure them with zip ties or hook-and-loop straps. The slides say teams are left standing idle every year because wires came loose on the field.
- Two debug methods are shown: Keil debug mode with breakpoints and watch windows, and printf over a USB virtual serial port read in XCOM. Use printf only while debugging and avoid calling it at a high rate.
- Safety habits: prop the robot up when testing on a table, keep a hand on the battery switch for untested code, and use the remote's right switch in its lowest position as the emergency stop.
- If the battery shuts itself off right after power-on, suspect a short circuit in the wiring. A burning-insulation smell means the same: switch off at once and trace the fault.

## Where to look

| Pages | Topic |
|---|---|
| 3-13 | Finding your way around the Keil project: file tree, jump to definition, search |
| 14-21 | Framework task flow: chassis task and control task |
| 22-30 | Device classes: motor, dual-loop PID, servo, remote control |
| 31 | Suggested order for writing user tasks |
| 34-35 | ST-Link programmer and wiring order |
| 36-38 | 3508/C620 and 2006/C610 motors, setting IDs |
| 39-41 | Center board, battery holder and battery |
| 42-45 | Remote receiver and C board wiring |
| 47-52 | Keil debug mode, breakpoints, watch windows |
| 53-55 | printf debugging over USB virtual serial port |
| 57-58 | Safety during testing and electrical safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
