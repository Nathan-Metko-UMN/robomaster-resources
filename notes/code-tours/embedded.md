<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Embedded and control: code tours

[Home](../../README.md) › [Code tours](README.md)

## Balancing robot control

- [Balance-Model-2026: wheel-legged robot dynamics and LQR gains in MATLAB (HKU Astar, 2026)](hkuastar-balance-model-2026.md): MATLAB scripts from HKU Astar that model a wheel-legged robot, solve its balance angles and print LQR gains as C arrays, with optional fits over leg length.
- [PinyCore: firmware for wheel-legged infantry, SCNU-PIONEER code, RMUC 2026](minhyuin-2026rmuc-zzwheellegged-no1-infantry.md): C++ and FreeRTOS firmware for a two-board wheel-legged infantry (RMUC 2026): balancing chassis, gimbal, shooter, auto-aim link, referee data and operator UI.
- [Purdue wlb: wheel-legged balancing infantry firmware, BoilerBots, season 2025](purduerm-wlb.md): C firmware for Purdue's wheel-legged balancing infantry: LQR balance, five-bar leg control, gimbal, shooter, referee system and a two-board CAN link.
- [Reborn (USTB) RM2024 wheel-legged infantry: balancing chassis firmware and LQR model](jerrygong0911-rm2024-reborn-legwheel-chassis.md): STM32F446 firmware and MATLAB LQR model for Reborn's RM2024 wheel-legged infantry chassis, with balancing, yaw follow, speed fusion and jumping.
- [RP_Balance: wheel-legged robot LQR models and Webots controller (RobotPilots, 2024)](williamgwok-rp-balance.md): MATLAB dynamics and leg-length-fitted LQR gains for a five-bar wheel-legged robot, with a C controller for Webots simulation; no real-robot firmware.

## Chassis and power control

- [26_Hero_Chassis: RoboMaster 2026 hero chassis board firmware, STM32H723 (team unknown)](tummmmmmy-26-hero-chassis.md): STM32H723 FreeRTOS firmware for a 2026 hero chassis: mecanum drive, power limiting, supercapacitor control and pneumatic step climbing; all rights reserved.
- [Chassis: STM32F405 firmware for a four-wheel omni wheel chassis (team unknown)](destine16-chassis.md): STM32F405 firmware that drives a four omni wheel M3508 chassis by remote, streams wheel and IMU data over USB, and includes Python tuning tools.
- [Omni-wheel test car: C-board chassis firmware with measured feedforward (season 2027)](stupid-lemon-2026-omni-wheel-test-car.md): STM32F407 C-board firmware for a four-wheel X-layout omni chassis with measured friction and inertia feedforward, plus Python tools for wheel identification and power calibration.
- [RM-Tihu-Sentinel: sentry swerve chassis firmware, Tihu (Pelican), 2027 season](kanyuuuu-rm-tihu-sentinel.md): STM32F407 FreeRTOS firmware in C++20 for a 2027 sentry swerve chassis, with odometry, slip detection, drive power limiting, and separate gimbal and shooter test apps.
- [RM2024-PowerModule: chassis power limiting code, ENTERPRIZE (HKUST), season 2024](hkustenterprize-rm2024-powermodule.md): C++ chassis power limiting for mecanum, omni, swerve and wheel-legged robots, with online motor loss fitting and supercapacitor energy control.
- [Rudder-Swerve-Control: STM32F407 swerve chassis control layer, Qiqi (SDUT), season 2026](lyhrmer-rudder-swerve-control.md): Swerve chassis control layer in C for STM32F407 with steering, drive, power and CAN code; needs a host project, compile fixes, and CAN output for two of the four modules.

## Dart and drone control

- [2026-RMUC-Dart: dart launcher firmware with robot-arm reload, Ambition, season 2026](ambition-control-code-2026-rmuc-dart.md): STM32F407 and FreeRTOS firmware for Ambition's 2026 dart launcher: firing state machine, servo-arm reload, vision-guided yaw and referee system link.
- [Dart-FYP: STM32 dart launcher firmware and test projects, NUS RoboMaster, 2026](nusrobomaster-dart-fyp.md): STM32 firmware for a four-dart launcher on DJI Dev Board A, with launcher and feeder state machines, DM motors over CAN, a touchscreen UI, KiCad files and bench tests.
- [RCS 2026 drone gimbal and shooter firmware, Xiamen University](hesui1-rcs-2026-drone-control.md): STM32H723 (DM-MC02) FreeRTOS firmware for a drone's gimbal and shooter, with auto-aim input, VT03 remote control and referee UI, by RCS of Xiamen University, 2026.
- [TRoMaC RM2025 dart launcher firmware: homing, auto-loading, vision aiming, firing](j-r-young-2025robmaster-flying-dart-embedded.md): STM32F4 FreeRTOS firmware for TRoMaC's 2025 dart launcher: 9 motors on two CAN buses, self-homing, 4-dart auto-loading, green-light yaw aiming and referee system input.

## Motor, sensor and remote drivers

- [damiao_mc02_bsp: DM-MC02 (STM32H7) board support package, drivers and examples](yssickjgd-damiao-mc02-bsp.md): STM32H7 board support package for the Damiao DM-MC02 with drivers, filters, DJI and Damiao motor classes, a full test, an empty starter project and a gyro mouse demo.
- [DJIMotorCtrlESP: ESP32 driver for DJI M3508, M2006 and GM6020 motors (HXC, CQUPT)](cqupthxc-djimotorctrlesp.md): ESP32 Arduino library that controls DJI M3508, M2006 and GM6020 motors over CAN with position and speed PID, from team HXC.
- [DM_Control_Python: Python library to drive Damiao motors from a computer over serial](cmjang-dm-control-python.md): Single-file Python library that controls Damiao motors from a computer over a serial port, with four control modes, register access and a two-motor test script.
- [IMU: raw BMI088 and IST8310 reading on an STM32F407, by Yujie Zang (November 2024)](zangyujie2004-imu.md): STM32F407 HAL demo that polls the BMI088 accelerometer and gyro over SPI and the IST8310 magnetometer over I2C, storing scaled values with no fusion or output.
- [rm_motors_can: SocketCAN driver for GM6020, M3508 and M2006 motors in Rust, C and C++](mjforan-rm-motors-can.md): Rust library with C and C++ bindings that commands GM6020, M3508 and M2006 motors and reads their feedback from a Linux computer over SocketCAN.
- [rm_motors_ros: ros2_control driver for GM6020, M3508 and M2006 motors over CAN](mjforan-rm-motors-ros.md): ROS 2 `ros2_control` plugin that drives GM6020, M3508 and M2006 motors over Linux SocketCAN, with a one-motor GM6020 demo and a simulation mode.
- [RoboMaster Development Board Examples: seven STM32F427 peripheral demos (DJI, 2018)](robomaster-developmentboard-examples.md): Seven small official STM32F427 demos: IMU, PWM, remote receiver, OLED, SD card, USB virtual serial port and UWB over CAN, each a separate Keil project.
- [underlying_driver: C++ CAN motor drivers for the RoboMaster Type C board, 2024](tessia-gabriel-underlying-driver.md): C++ CAN motor drivers for DJI, DAMIAO, LK and Haitai motors on the Type C board, with one shared base class, a PID class and test tasks.
- [unitree_actuator_sdk: Unitree SDK to drive GO-M8010-6, A1 and B1 motors over serial](unitreerobotics-unitree-actuator-sdk.md): Unitree's Linux SDK for driving GO-M8010-6, A1 and B1 motors over a serial port, with C++ and Python examples, packet layouts and motor ID tools.
- [venom_serial_driver: ROS 2 to DJI C board serial bridge (Venom-Algorithm, 2026)](venom-algorithm-venom-serial-driver.md): ROS 2 Humble Python driver that sends chassis and auto-aim commands to a DJI C board over serial and publishes robot and game status.
- [XRobot BMI088: LibXR driver for the Bosch BMI088 IMU with heater and gyro calibration](xrobot-org-bmi088.md): Single-header C++ LibXR driver for the Bosch BMI088 IMU over SPI, with timestamped gyro and accelerometer Topics, PID heater control and shell-based gyro calibration.

## Engineer arm control

- [engineer-amorph: two-arm engineer robot control and vision, Xidian IRobot, 2026](xdu-irobot-engineer-amorph.md): Xidian IRobot 2026 engineer robot code: STM32H7 firmware for two 6-joint arms and a swerve chassis, Jetson energy unit vision, MoveIt pick planning and custom controllers.
- [fluorite: ROS 2 control stack for an engineer robot, IRobot (Xidian University), 2025](xdu-irobot-engineer-fluorite.md): ROS 2 C++ control stack for a 2025 engineer robot: swerve chassis, 6-joint arm with MoveIt and behavior trees, vacuum system, operator UI and custom controller.
- [gravity_identification: 6-DOF arm gravity fitting, ROBOTZ (Guangxi University), 2026](yagami-light7-gravity-identification.md): Python tools that log joint angles and torques from a 6-DOF arm, check them against a URDF model, and export per-joint gravity compensation functions as a C header.
- [IK-Geo: analytic inverse kinematics for 6-axis robot arms, by rpiRobotics](rpirobotics-ik-geo.md): Finds all joint-angle solutions for 6-axis robot arms from geometric subproblems, with MATLAB and Rust solvers, partial C++ ports and Python subproblems.
- [Illini RoboMaster 2026 engineer arm: MoveIt 2 and AprilTag cube teleoperation](illini-robomaster-engineer2026-control.md): ROS 2 Humble and MoveIt 2 control for a 6-axis engineer arm, steered by moving an AprilTag cube in front of a webcam, with a UART bridge and a main controller emulator.
- [OmniX_Engineer: engineer robot and custom controller firmware, OmniX, season 2026](chenxi-li24-omnix-engineer.md): STM32H723 FreeRTOS firmware for OmniX's 2026 engineer robot (arm and swerve chassis) and its custom controller, linked over the VT03 video link.
- [rm_engineer: ROS 1 MoveIt arm control for engineer robots, DynamicX (GDUT)](rm-controls-rm-engineer.md): ROS 1 and MoveIt packages from DynamicX (GDUT) for engineer robot arms: YAML step sequences, custom planning, trajectory teaching, custom controller and XR control.
- [STM32 matrix and robot arm math library, Jiaoloong (SJTU), season 2023](sjtu-robomaster-team-matrix-and-robotics-on-stm32.md): C++ matrix and robot arm library for STM32 with DH models, kinematics, Jacobian, iterative IK and Newton-Euler dynamics, plus a C board demo.

## Reusable firmware frameworks

- [CAT_BSP (H7_BSP): STM32H7 FreeRTOS firmware base for the Damiao DM-MC02 board](mermaidfar-h7-bsp.md): STM32H723 FreeRTOS firmware base for the Damiao DM-MC02 board with CAN, IMU, health monitoring and DJI, Damiao and QD4310 motor drivers; the robot control task is left empty.
- [H7-Framework: STM32H723 robot control framework with a catapult hero app (2026)](ckq1115-h7-framework.md): STM32H723 FreeRTOS framework in C with CAN device tables, pub/sub topics, IMU filters, swerve math and power limiting; the catapult hero and sentry apps are unfinished.
- [Horizon Control Framework: multi-robot STM32 firmware, Horizon (NCST), season not stated](ncst-horizon-rm-horizon-control-framework.md): STM32 F407 and H723 firmware with shared drivers and separate apps for a catapult hero, mecanum, omni and wheel-legged infantry, and a dart launcher.
- [librm: C++17 driver and control library for STM32 and Linux, IRobot (Xidian), 2026](xdu-irobot-librm.md): C++17 library from Xidian's IRobot team with CAN, serial, motor, IMU and referee drivers plus chassis math and power limiting for STM32 and Linux.
- [LibXR: C++20 hardware and OS abstraction library, WEILAI (Qingdao University)](xrobot-org-libxr.md): C++20 library that lets the same embedded code run on STM32, CH32, ESP32, HPMicro, MSPM0, Linux and Webots, with common driver, thread, timer and messaging classes.
- [Mambo: Zephyr RTOS motor, chassis and IMU module for RoboMaster boards](ttwards-mambo.md): Zephyr RTOS module with motor, chassis, IMU and communication drivers, samples and simulator tests for RoboMaster boards A and C and the Damiao DM MC02.
- [Proteus: shared STM32F407 Type C firmware for Artemis (University of Alberta) robots, 2026](uarm-artemis-official-proteus.md): Shared C++ FreeRTOS firmware for the Type C board that runs Artemis hero, infantry and sentry robots, with per-robot config headers and PC unit tests.
- [rm_controllers: ROS 1 ros_control controllers for RoboMaster robots (rm-controls)](rm-controls-rm-controllers.md): ROS 1 ros_control plugins in C++ for RoboMaster chassis (omni, mecanum, swerve, balancing, wheel-legged), gimbal with trajectory solvers, and shooter.
- [sp_middleware: C++ STM32 device and control library, Tongji SuperPower, 2025 season](hdming6-sp-middleware.md): C++ library for STM32 robots with drivers for DJI, Damiao, LK and DDT motors, IMU, remote, referee system and operator screen, plus PID and chassis math.
- [TEFCtrl: STM32H723 robot controller template on RT-Thread (team not stated, 2026)](szturin-tefctrl-dmstm32h7-rtt.md): STM32H723 firmware template on RT-Thread with a mecanum chassis task, power limiting and DJI, Damiao, Unitree and Snail motor drivers; gimbal and shooter tasks are empty.
- [UICRM-Embedded: STM32 robot firmware and shared C++ library, UIC RoboMaster (BNBU)](uic-robomaster-uicrm-embedded.md): STM32 FreeRTOS firmware from UIC RoboMaster: shared drivers and control library plus full programs for several robots and a projectile purchase button box.

## Gimbal and shooter control

- [gimbal-tool-suite: gimbal dynamics identification and feedforward, IRobot (Xidian), 2026](xdu-irobot-gimbal-tool-suite.md): Python and C++ tools that log yaw-pitch gimbal motion, fit 9 inertia, mass-offset and friction parameters, and compute feedforward torque on an STM32.
- [Gimbal: two-axis gimbal control module for LibXR, WEILAI (Qingdao University)](qdu-robomaster-gimbal.md): Single-header LibXR module that controls a pitch and yaw gimbal with IMU angle and rate loops, torque output, feedforward, gravity compensation and patrol mode.
- [Mid_Infantry: infantry gimbal and shooter board firmware (STM32F407), RM2026](actorthinker-mid-infantry.md): STM32F407 gimbal-board firmware for a two-board RM2026 infantry: IMU attitude, yaw/pitch control, shooter with jam reversal and heat limit, USB vision link and CAN link to the chassis.
- [YAW_Auto_Controller: gimbal yaw LQR + ESO torque controller (NJUST, 2026)](lamdaday-yaw-auto-controller.md): Standalone C yaw torque controller for auto-aim with LQR, feedforward and a disturbance observer (ESO), plus a MATLAB gain script, from NJUST's 2026 infantry.

## Referee system and custom client UI

- [customClient: RoboMaster 2026 operator client in Electron and Vue 3 (team not stated)](luckylca-customclient.md): RoboMaster 2026 operator client in Electron and Vue 3 with MQTT data, UDP and custom H.264 video, an editable HUD and key scripts; only the hero view is adapted.
- [Referee: RM2027 referee system serial protocol library in C11 (CUBOT, season 2027)](cubot-robomaster-referee.md): C11 library that parses and sends RoboMaster 2027 referee system serial frames and draws the operator client UI, with no HAL, RTOS or heap needed.
- [RM UI Generator: turns .rmui designer files into C code for the operator UI](bismarckkk-rm-ui-generator.md): CMake script and C++20 generator that turn .rmui designer files into static or dynamic C code for drawing the operator UI through the referee system.
- [rm-client: RoboMaster 2026 custom client in the browser (React + Node.js), team not known](dkjsiogu-lab-rm-client.md): Browser-based RoboMaster 2026 custom client: a Node.js backend bridges match-server MQTT data and HEVC video to a React page and sends operator commands back.
- [rm-native-viewer: Rust viewer for the 0x0310 custom client video link (2026 season)](dkjsiogu-rm-native-viewer.md): Rust viewer for Ubuntu that receives 300-byte 0x0310 H264 packets over MQTT, decodes them with ffmpeg and shows video with telemetry; the sender is not included.
- [RM2027 custom client backend: MQTT and HEVC video link (Transistor, Beihang, 2027)](buaa-transistor-alg-rm2027-customterminal-communicationbackend.md): C++17 client, test server with MQTT broker, and HEVC video link code for the RoboMaster 2027 custom client protocol V1.0.0, with C and Python APIs and PyQt5 panels.
- [RM26 Custom Client: Qt operator client and match simulator, Fudan Nebula EGA, 2026](clearwei-rm26-client.md): Code tour of Fudan Nebula EGA's 2026 Qt operator client and Python match simulator: start-up, MQTT and UDP data paths, settings, reusable parts and known faults.
- [rmproto-2027: RoboMaster 2027 protocol in Go and Protobuf, season 2027, team unknown](yyx123-code-rmproto-2027.md): Go module with Protobuf messages for the RoboMaster 2027 custom operator client and a serial port package, based on protocol V1.0.0 (2026-10-29).
- [RoboMaster UI-Studio: browser designer and simulator for the operator UI (2027)](youyucat-robomaster-ui-studio.md): Browser tool to design the RoboMaster operator UI, check 2027 `0x0301` limits, export C code and replay UI from C, ELF, `.bin` or serial data.
- [SPR_Client_27: RoboMaster 2027 custom operator client and simulator (SPR, CUP Beijing)](spr-algorithm-spr-client-27.md): Qt6/QML operator client for RoboMaster 2027 with pilot HUD, command screen, MQTT and HEVC video input, and a Python match simulator, by SPR.
- [ZHUXI Client Lab: RoboMaster operator and radar desktop client (ZHUXI, 2026)](rm-zhuxi-zhuxi-client-lab.md): Desktop client for RoboMaster operators and radar stations: 2026 MQTT match data, keyboard and mouse control, H.265 video link and an XML-configured HUD, in Rust and Vue 3.

## Full robot firmware from teams

- [24_Wolf_4Wheel_Infantry: swerve infantry chassis and gimbal firmware, 2024](realgsy-24-wolf-4wheel-infantry.md): STM32 and FreeRTOS firmware for a 2024 swerve infantry, with one Keil project for the chassis and one for the gimbal, shooter, IMU and vision link.
- [26_Hero_Gimbal: 2026 hero gimbal board firmware (STM32H723, team not known)](tummmmmmy-26-hero-gimbal.md): FreeRTOS firmware for the STM32H723 gimbal board of a 2026 hero: gimbal, six friction wheels, feeder wheel, vision and video link. Chassis code is in a separate repository.
- [Basic_Third_Hero: dual-board hero robot firmware on STM32F407, season 2026](astershining-basic-third-hero.md): Two-board STM32F407 firmware for a mecanum-wheel hero, with VT03/DT7 input, six friction wheels, supercapacitor power control, operator UI and H.264 video forwarding.
- [HUST_Infantry_2023: infantry chassis, gimbal and IMU firmware (Langya, HUST, 2023)](hustlyrm-hust-infantry-2023.md): HUST Langya 2023 infantry firmware: STM32F405 chassis and gimbal boards with swerve or mecanum drive, power limiting, supercapacitor control and operator UI, plus an STM32F042 IMU board.
- [Infantry__demo: infantry robot firmware for the DJI C board, team not known, 2026](charlotte-nao-infantry-demo.md): STM32F407 and FreeRTOS infantry demo: VT13 remote, Mahony attitude filter, gimbal and chassis control, feeder jam reversal, and USB auto-aim input.
- [Infantry_RMUC_2026: two-board mecanum infantry firmware, RMUC 2026, team not known](lamdaday-infantry-rmuc-2026.md): STM32F407 FreeRTOS firmware for an RMUC 2026 mecanum infantry, split across chassis and gimbal boards, with LQR gimbal control, power limiting, shooter and operator UI.
- [Meta-Embedded: multi-robot ChibiOS firmware, Meta Team (ZJU-UIUC), season 2024](meta-team-meta-embedded.md): ChibiOS firmware for the RoboMaster Type A board with targets for infantry, hero, engineer, sentry, drone and dart launcher, plus PID tuning programs and unit tests.
- [Meta-ROS: ROS 2 control stack for hero, sentry, infantry and engineer, Team Meta](meta-team-meta-ros.md): ROS 2 robot control code from Team Meta with ros2_control chassis, gimbal and shooter controllers, a hero launch file, Gazebo simulation, and an older topic-based stack for other robots.
- [NYU Spectre: STM32H7 firmware that configures itself per robot (Ultraviolet, 2026)](wafleem-nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs.md): FreeRTOS firmware for a custom STM32H743 board that loads hero or infantry motor, PID, shooter and power settings from the referee system's robot ID.
- [nyush_rm_control: infantry, hero and sentry firmware, NYUSH Robotics Club, 2026](alanzhu2006-nyush-rm-control.md): STM32F407 FreeRTOS firmware for infantry, hero and sentry from NYU Shanghai, with a two-module swerve sentry chassis, USB velocity input and English setup guides.
- [Origin 2026 sentry firmware: swerve chassis board and gimbal board (ECUST)](shiki0311-origin-2026-autosentry-control.md): Two-board STM32F407 firmware in C for Origin's season 2026 sentry: swerve chassis with power limiting and speed estimation, plus a two-stage yaw gimbal.
- [QKRT qkrt-mcb: infantry, hero and sentry firmware on Taproot, 2026 season](qkrt-rm-qkrt-mcb.md): QKRT's 2026 Type C board firmware for infantry, hero and sentry, built on Taproot, with gimbal-relative chassis drive and navigation input from an onboard computer.
- [reATRM: ROS 2 robot control on RMCS, JinGang (Hebei Normal University), 2026](jingangrobo-reatrm.md): ROS 2 C++ control stack based on RMCS that runs infantry, sentry and hero gimbal, chassis, shooter and referee UI at 1 kHz on the onboard computer.
- [RM2025 hero robot firmware: STM32 gimbal board and HPM6750 swerve chassis board (2025)](starliliko-rm2025-hero-robot.md): RM2025 hero firmware: an STM32F407 C board runs operator input, gimbal and shooter, and an HPM6750 runs an 8-motor swerve chassis with power limiting and a supercapacitor link.
- [RM2026 hero gimbal board firmware for DM-MC02, FZSD (Fuzhou University)](qianmonai-rm2026-hero-up-board-code.md): STM32H723 FreeRTOS firmware for a 2026 hero gimbal board: dual-yaw Damiao gimbal, M3508 friction wheels, video link remote, USB vision and a CAN link to the chassis board.
- [RM2026: STM32 firmware for infantry, hero, drone and dart, 2026 season, team not known](kunkunwei-rm2026.md): STM32 FreeRTOS projects for a wheel-legged infantry, two heroes, a drone gimbal and a dart, with MATLAB wheel-leg simulations and motor PC tools.
- [RM25_firmware: STM32H7 firmware for four robot types, UBC PacificSpirit, 2026](wele0612-rm25-firmware.md): C firmware from UBC PacificSpirit for STM32H7 gimbal and chassis boards, covering hero, sentry, omni wheel infantry and a balancing infantry whose legs are disabled.
- [RMPP: C++ robot firmware for sentries, a wheel-legged robot and a target car (NJUPT)](njupt-robomasters-rmpp.md): C++ firmware from NJUPT for STM32F407 and STM32H7 boards, with apps for two sentries, a wheel-legged robot and a target car over shared control libraries.
- [RP_HERO: two-board mecanum hero firmware, RobotPilots (Shenzhen University), RM2023](williamgwok-rp-hero.md): Two-board STM32F4 firmware for RobotPilots' RM2023 mecanum hero: chassis, gimbal and shooter control, referee data relay, operator UI, and a practice outpost prop.
- [sentry26: two-board STM32F407 sentry firmware, HAL and FreeRTOS (team unknown, 2026)](da-zhexue-sentry26.md): 2026 sentry firmware in C for two STM32F407 boards: omni wheel chassis with large yaw axis, and small gimbal with shooter. Power limiting is disabled.
- [Swerve-drive infantry firmware for four boards, South China Tiger (SCUT), RM2021](scutrobotlab-rm2010-agvinfantry.md): Code tour of the RM2021 swerve infantry firmware from South China Tiger: gimbal, wheel and power, steering, and servo boards, with CAN IDs, tasks, gains and porting notes.
- [TR-mbed: Mbed OS robot firmware for STM32 Nucleo, Triton Robotics (UC San Diego), 2026](triton-robotics-tr-mbed.md): Mbed OS C++ firmware for STM32 Nucleo that runs Triton Robotics' infantry, hero and sentry, with motor drivers, referee UI and a Jetson link; the engineer is a stub.
- [UICRM-Embedded: shared C++ robot firmware, UIC RoboMaster (BNU-HKBU UIC), season 2026](uic-robomaster-uicrm-embedded-zzy.md): C++ FreeRTOS firmware from UIC RoboMaster with shared STM32 board support, device examples and separate programs for hero, sentry, dart launcher and other robots.
- [WHURM2027_sentry_mc02: two-board sentry firmware, Wuhan University, season 2027](bayekq-whurm2027-sentry-mc02.md): Wuhan University 2027 sentry firmware for two DM-MC02 boards: omni chassis control, power limiting, safety checks, EKF attitude and a board link, with no gimbal or shooter control yet.
- [withSolitude/26_robomaster: hero and infantry firmware, RM2026, team not known](withsolitude-26-robomaster.md): RM2026 STM32 firmware for a two-board hero and an infantry, in five layers based on USTC's framework, with Damiao gimbal motors, an IMU filter and jam clearing.
- [XDU-IRobot embedded-2026: shared STM32F407 firmware for many robots (season 2026)](xdu-irobot-embedded-2026.md): Xidian IRobot 2026 C board firmware: shared gimbal, chassis and shooter controllers with separate drone, sentry, dart launcher, omni wheel car and test gimbal targets; several are unfinished.
- [Zhongzhou Zhulong 2026 engineer robot firmware for three STM32H723 boards](no-saying-2026-zzu-engineer.md): FreeRTOS firmware in C for a 2026 engineer robot: three STM32H723 projects for the chassis, remote receiver and gimbal boards, based on Hunan University's basic_framework.
- [ZJUI-META hero firmware: swerve chassis, gimbal and shooter on STM32H723 (RMUL 2026)](hanbinzheng-hero.md): STM32H723 C firmware for the ZJUI-META RMUL 2026 hero: swerve chassis, gimbal with IMU yaw control, six-wheel shooter, referee UI and an unfinished auto-aim link.
- [ZLLC RMUC-2025: chassis and gimbal firmware for an STM32F4 infantry robot (2025)](zllcmosasaurus-rmuc-2025.md): Two-board STM32F4 C++ firmware for a ZLLC 17 mm infantry robot: four-wheel chassis, gimbal, shooter, board link and operator screen drawing.

## Attitude and state estimation

- [RoboMaster C Board INS Example: quaternion EKF attitude, Wings of Dream, 2022](wanghongxi2001-robomaster-c-board-ins-example.md): Type C board firmware that estimates attitude and x/y gyro bias from the BMI088 IMU with a quaternion EKF, chi-square rejection of motion acceleration and IMU heating.

## Embedded dev tools

- [Controlry: GM6020 motor control trainer with Unity simulator, DreamChaser (BIT)](santerc-controlry.md): Windows motor control trainer: a Unity GM6020 simulator linked by TCP or UART, plus a C++ backend with a speed PID and a live tuning window.
- [HAJIMI: browser IDE to build, flash and debug Zephyr firmware on RoboMaster boards](captainkaz-hajimi.md): Browser-based IDE that builds, flashes and debugs Mambo and Zephyr firmware on RoboMaster boards A and C and the dm_mc02, with tools for AI agents.
- [RP_Log / TF_Log: robot-side UART logger and SD card recorder, SZU RobotPilots, 2026](20141228-ec-rp-log.md): C log library that queues robot messages and sends them over UART to an STM32F103 board that records them on a microSD card.
- [Tuning Studio: read, watch and tune running firmware over SWD (Rust CLI and VS Code)](hxyulin-tuning-studio.md): Rust command-line tool, VS Code extension and firmware crate to read, plot and tune variables of a running microcontroller by name over SWD, on macOS or Linux.

## Embedded tutorials

- [Controller_Dev_C_Demo: 25 Type C board demos with GCC builds, McMaster RoboMaster, 2026](macrobomastercontrolteam-controller-dev-c-demo.md): 25 STM32F407 demo projects for the RoboMaster Type C board, from LED blink to a full robot, with English comments and GCC Makefiles; compiled but not tested on hardware.
- [Development-Board-C-Examples: STM32 lessons for the RoboMaster Type C board (DJI)](robomaster-development-board-c-examples.md): DJI's numbered STM32 example projects for the RoboMaster Type C board, from blinking an LED to CAN motors, IMU attitude, chassis, gimbal and full robot firmware.
