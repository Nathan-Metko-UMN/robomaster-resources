<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Mechanical: notes on repositories

[Home](../../README.md) › [English notes on Chinese repositories](README.md)

## Balancing and wheel-legged infantry

- [27wheel_leg: wheel-legged infantry design files, 2027 season (team not stated)](lanstic-rm-27wheel-leg.md): SolidWorks and STEP design files, BOM, CNC parts list and chassis URDF for a wheel-legged infantry robot, with Damiao motor and board SDKs but no control code described.
- [LinkageLengthSolver: five-bar leg link length search in MATLAB (Alliance, NJUST)](alliance-ec-linkagelengthsolver.md): MATLAB scripts that search five-bar leg link lengths for a balancing infantry, filtering by foot workspace and then ranking by motor torque.

## CAD part libraries

- [RoboMaster CAD RAG: local search tool for 2,617 open-source RoboMaster CAD files](haku-nomisugiru-robomaster-rag.md): Local Windows search service that finds existing RoboMaster CAD among 2,617 files by function, part number, specs or reference model, and downloads the originals.

## Chassis, wheels and suspension

- [Heilongjiang University portfolio: four-bar suspension chassis and infantry, 2026](luopan-l-luopan-portfolio.md): Student portfolio showing a four-bar suspension chassis with a parts list of about 115 items (about 2,419 RMB) and a center-feed infantry, with photos but no CAD.
- [rm_suspension: rigid-body suspension simulator for RoboMaster chassis (2020)](qiayuanl-rm-suspension.md): C++ and ROS 1 simulator for checking RoboMaster suspension designs in drop, stairs, ramp jump, braking and diagonal ramp scenes, with RViz and rqt_plot output.

## Custom controllers

- [Custom-controller: six-joint custom controller firmware, Guizhou University printk, 2026](threfire-custom-controller.md): STM32H723 firmware for a six-joint custom controller with ZDT X42 motors, gravity compensation, kinematics and 0x0302 data frames; committed in gravity-only mode.

## Design standards and tutorials

- [rm-sim: Windows desktop stress analysis (FEA) for robot parts, by HLX-CPU](hlx-cpu-rm-sim.md): Windows Python program that checks the strength of robot parts and small assemblies from STEP files using CalculiX, with reports in Chinese.
- [RoboMaster Mechanical Skill: SolidWorks design and review skill for AI agents (ARTINX, 2027)](dongnewman-robomaster-mechanical-skill.md): Codex skill from ARTINX that gives an AI agent RoboMaster SolidWorks design rules and a referee CAD model index; suited to local edits, not full layouts.

## Drones (aerial robots)

- [GMASTER AirLab: offline drone design and pre-inspection workbench (GMASTER, 2027)](mstw666-air-lab.md): Offline Windows and HTML workbench from GMASTER for viewing drone CAD, tracking BOM, weight and size, and preparing for 2027 season inspection.

## Engineer robots and arms

- [26-EngBot: engineer robot CAD, BOM and arm/chassis firmware, SPR, RoboMaster 2026](horacech-26-engbot.md): SPR's RoboMaster 2026 engineer robot: SolidWorks CAD, DXF plate files, BOM, and separate STM32F407 FreeRTOS firmware for arm and chassis, published as development material.
- [DIY 6-axis arm on Unitree GO-M8010-6 motors: CAD, MuJoCo model and MoveIt 2 config](zhaowuc-unitree-go-m8010-6-diy-6axis-robot-arm.md): CAD, MuJoCo kinematic model and MoveIt 2 config for a DIY six-axis arm with GO-M8010-6 and DM-G6220 motors; dynamics values are placeholders and ROS 2 control is still planned.
- [Panther: low-cost 6-axis sheet-metal robot arm on Damiao motors (team not known)](wech1ng-panther-robotarm.md): Low-cost six-axis arm using Damiao motors and about 250 RMB of sheet metal, with CAD, BOM, URDF export and a ROS Noetic workspace with MoveIt.

## Practice field and props

- [27-VeryNoisyFans: practice power rune adapted from Southeast University's PowerRune24](ldh114514-27-verynoisyfans.md): Large power rune practice target adapted from Southeast University's PowerRune24, with ESP-IDF firmware, hardware files and a Python Bluetooth control panel.
- [armor-plate: handheld practice target made from scrapped RoboMaster armor plates](cygnomatic-armor-plate.md): PCB and C firmware that turn scrapped RoboMaster armor plates into rechargeable handheld targets with hit detection, selectable color and ID, and chaining.
- [CoRE rulebook archive with field, damage panel and radio module CAD](scramble-robot-archive-core-rulebook.md): Known problems and fixes from the issue threads of scramble-robot/Archive-CoRE-Rulebook.
- [DAFU: load-cell sensing board for a power rune with ring scoring, Future (Qingdao Univ.)](qdu-robomaster-weilai-dafu-hw.md): KiCad 10 board that reads four 50 kg half-bridge load cells for ring scoring on a homemade power rune, with production files but no firmware or measured impact data.
- [EnergyMachine_BluetoothControl: practice power rune firmware with phone control (RP27-EC)](rp27-ec-energymachine-bluetoothcontrol.md): Practice power rune firmware for a DJI C board, five STM32F1 blade boards and an ESP32 phone link, with small and large rune modes; this version has no reported hardware run.
- [EnergyMechanism: electronics and debug firmware for a practice power rune](foreverpig-energymechanism.md): Netlists and STM32G474/ESP32 debug firmware for a practice power rune; CAN and UART are tested, but the blade board is unproven and motor drive and light effects are missing.
- [PowerRune26: practice power rune firmware and control program for 2026 rules](suiyi29-powerrune26.md): ESP32 firmware and a Python Bluetooth control program for a practice power rune, adapted from Southeast University's PowerRune24 to the 2026 rules.
- [RoboMaster TargetVehicle v1.0: firmware for a moving, rotating practice target](wjh66-del-robomaster-target-vehicle.md): Type C board firmware for a remote-controlled practice target that slides on two M3508 motors and spins on a third; manual control only, no CAD.
- [Robomaster-ble-remote: Flutter BLE remote app for an ESP32 practice target robot (2026)](spaaaace-yyj-robomaster-ble-remote.md): Flutter app that drives an ESP32 practice target robot over BLE, with a documented JSON protocol and STM32 updates over WiFi; robot firmware is not included.

## Standard (infantry) robots

- [Infantry mechanical design archive: two generations of SolidWorks CAD (team not stated)](samwongc-robomaster-infantry-mechanical-design.md): SolidWorks CAD, drawings, BOMs and test videos for two generations of infantry chassis and gimbals, with omni wheels and a parallelogram wheel mechanism; assemblies unchecked.
- [Lansan: low-cost omni wheel infantry robot for recruit training (team not stated, 2026)](buke18-robomaster-soldier-robot.md): Omni wheel training infantry robot costing about 900 to 1500 RMB, with CAD, custom STM32 boards, FreeRTOS firmware and an assembly manual.
- [MXI4: experimental infantry test platform, Chongqing University MechaX, 2023 season](cquqianli-mxi4.md): CAD and control code for an experimental MechaX 2023 infantry testing coaxial pitch/yaw drive, a wire-pulled magazine lid, light omni wheel modules and an FDM-printed feeder.

## Sentry robots

- [CoRE Auto Turret 2024: hardware overview and assembly guide (Scramble, Japan)](scramble-robot-core-autorobot-2024-general.md): Specifications, CAD links and assembly guide for the 2024 CoRE automatic turret from Japan, built with GM6020 and M3508 motors; control code is in two separate repositories.

## Shooters and friction wheels

- [Bullet_Charger: PT4115 LED driver board for charging fluorescent projectiles (Future, QDU)](qdu-robomaster-bullet-charger.md): KiCad design and fabrication files for a 14.3 x 17.5 mm PT4115 constant-current driver (6-30 V in, about 0.56 A total) for LEDs that charge fluorescent projectiles.
