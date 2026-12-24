<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Electrical: notes on repositories

[Home](../../README.md) › [English notes on Chinese repositories](README.md)

## CAN, wireless and adapters

- [C3-sender-IDF5: ESP32-C3 UART to ESP-NOW wireless bridge, NJUPT RoboMasters, 2026](njupt-robomasters-c3-sender.md): PlatformIO firmware that turns two ESP32-C3 boards into a two-way ESP-NOW radio bridge for RoboMaster 2026 serial protocol frames of up to 1470 bytes.
- [CDTP: small C packet protocols for UART, SPI and I2C links, by Yanzhen Zhu (AcmeTech)](zhuyanzhen1-cdtp.md): Portable C packet protocols for UART, SPI and I2C in three sizes: up to 3 bytes, up to 128 bytes, or unlimited; you supply single-byte send and receive.
- [DualBoard: gimbal-to-chassis CAN link module, PLDX (GUET), season 2027](guet-pldx-dualboard.md): C++ LibXR module by PLDX that links gimbal and chassis boards over CAN, carrying motion commands, chassis velocity, sentry decisions and 2027 referee data.
- [gary_can: SocketCAN send, receive and bus monitor library for ROS 2 (GMaster, XJTLU)](gmasterembeddedgroup-gary-can.md): C++ ROS 2 library for non-blocking CAN send and receive on Linux through SocketCAN, with a lifecycle node that reports offline devices, bus errors, load and per-ID message rate.
- [Remote Control: Android BLE app and STM32H723 driver to replace the DT7 (2027)](norlive666-remote-control.md): Android app with joysticks, sliders and custom buttons that replaces the DT7 over a BT630 BLE module, with an STM32H723 receiver driver in C.
- [rm-transport: serial and CAN communication framework for ROS 2 or plain C++ (2025)](kidecr-rm-transport.md): C++20 serial and CAN communication framework for ROS 2 or plain C++, with YAML port setup and automatic failover between ports.
- [rm_usb2can: USB-to-CAN, UART and DBUS adapter boards for x86 computers (DynamicX)](rm-controls-rm-usb2can.md): USB adapter boards from DynamicX that add CAN, UART and DBUS ports to an Intel NUC or other x86 computer, with Gerbers, BOMs and candleLight-based firmware.
- [ROS2_LIBXR: ROS 2 to LibXR two-way serial bridge, QDU VRobot (Qingdao University), 2026](qdu-vrobot-ros2-libxr.md): ROS 2 workspace that bridges a sentry's onboard computer and its LibXR control board over UART, carrying referee data, gimbal angles, chassis velocity and pose commands.
- [Simulated Video Transmission: STM32F103 UART bridge for a custom controller, 2026 season](055kiler-simulated-video-transmission.md): STM32F103 firmware that bridges a custom controller's RS232 port (115200) and a robot's video link UART (921600) in both directions, tested only in loopback.
- [SX1281: driver module for Semtech SX1281/SX1280 2.4 GHz radios (XRobot/LibXR)](xrobot-org-sx1281.md): Polled C++ SPI driver for Semtech SX1281/SX1280 2.4 GHz radios in LoRa, GFSK or FLRC mode, packaged as an XRobot module that needs LibXR.
- [TTLtoCANforTOF: UART-to-CAN adapter board for ToF sensors (Future, Qingdao University)](qdu-robomaster-ttltocan.md): KiCad 10 design for a 36 x 20 mm STM32G0B1 board that powers a ToF sensor from 24 V and links its UART to CAN; firmware is not included.

## Debug probes and test gear

- [H750_2027_Demo: STM32H750 board bring-up test firmware, CUBOT, 2027 season](cubot-robomaster-h750-test-demo.md): CUBOT's 2027 FreeRTOS test firmware for a custom STM32H750VB board, checking CAN, UART, USB and the BMI088 IMU, with a pin table and flashing steps.
- [Power_Meter: STM32C011 + INA228 power meter firmware, JinGang (Hebei Normal University)](jingangrobo-power-meter.md): STM32C011 and INA228 power meter firmware with an OLED menu, 500 Hz binary serial output and a 50 Hz ESC test output; no PCB files.
- [RM2025 Tiny JLink: 20 x 12 x 5 mm SWD debug probe, HKUST ENTERPRIZE, 2025](hkustenterprize-rm2025-tiny-jlink.md): KiCad files for a 20 x 12 x 5 mm USB-C SWD debug probe on an APM32F103CBT6, about 15 RMB each in batches, running ST-Link or J-Link OB firmware.
- [RM2025 Wireless J-Link: Wi-Fi SWD debug probe on Allwinner V3S, HKUST ENTERPRIZE](hkustenterprize-rm2025-wireless-jlink.md): Wi-Fi SWD debug probe (41x39x5 mm) from HKUST that shares an onboard J-Link-OB through Allwinner V3S Linux, with board files, SD card image and build guide.

## Controller boards

- [RM2025 G4 Main Control Board V2: STM32G473 two-board stack, HKUST ENTERPRIZE, 2025](hkustenterprize-rm2025-g4-maincontrolboard-v2.md): KiCad 8 design files for HKUST ENTERPRIZE's 2025 STM32G473 main controller, a 60x40 mm core and expansion board stack with IMU, 3 FDCAN and RS485.
- [RoboMas-Controller: STM32F446RE controller board for M2006 and M3508 motors](hori296-robomas-controller.md): STM32F446RE board and firmware that control up to four M2006 or M3508 motors in speed or position mode over CAN, with PCB production files.
- [STM32G473 main controller board set, HKUST ENTERPRIZE, RoboMaster 2024](hkustenterprize-rm2024-maincontrolboard.md): KiCad 8 design files for HKUST ENTERPRIZE's 2024 STM32G473 main controller, with core, extension and debug boards, production files and a CubeMX template.

## Motor drivers and ESCs

- [DengFOC ESP32 Motor Control: M2006 and M3508 over UART with web pages and PID tuning data](batmancris-dengfoc-esp32-motor-control.md): ESP32-S3 PlatformIO firmware that runs four M2006 and two M3508 motors through DengFOC drivers over UART, with Wi-Fi control pages and six-axis PID tuning data.
- [miniFOC: low-cost brushless motor FOC driver](zhuyanzhen1-minifoc.md): Known problems and fixes from the issue threads of ZhuYanzhen1/miniFOC.
- [rm3508_can_opensource: RM3508 / C620 CAN adapter board, ACTION Lab (Northeastern, China)](neuaction-rm3508-can-opensource.md): STM32F405 CAN adapter board and firmware that runs 1 ms speed and position loops for RM3508 motors through C620 ESCs, with Altium design files.
- [RoboMotor: open-source FOC driver boards for DJI M3508 and GIM6010-8 motors](baoqi-zhong-robomotor.md): KiCad 8 driver boards and STM32G4 FOC firmware for DJI M3508 (24 V 20 A) and GIM6010-8 (24 V 40 A) motors, with M3508/C620-compatible CAN.
- [Sensor_FOC: custom FOC motor driver firmware for the DJI M3508 (STM32F405, STM32G431)](52violet1314-sensorfoc-m3508.md): Custom FOC firmware for the DJI M3508 on an STM32F405 with CAN control and fault codes, plus a Simulink model; the main STM32G431 version is described but its folder does not open.

## Power distribution and batteries

- [Energy-feedback converter load tester, STM32G474 (Guangxi University, 2025 TI Cup)](yagami-light7-2025-ti-electronic-source-a.md): STM32G474 three-phase inverter and rectifier with energy feedback from Guangxi University's 2025 electronics contest entry, with firmware, PCB files and Simulink models; not a robot part.
- [Kangwei Yang hardware portfolio: capacitor balancer, dart power board, launcher I/O board](kangweiyang-personal-portfolio.md): Images and specifications for a dart power board, a dart launcher STM32 board and a 58 x 75 mm capacitor balancer; only the dart power board links to design files.
- [Refere-System: DIY referee-style power monitor firmware (STM32F103RC), by Andoray-30](andoray-30-refere-system.md): STM32F103RC firmware that measures voltage, current and power with an INA240A1, reports over UART, and opens a relay above 60 W.

## IMUs and sensors

- [GY-H1: six-axis IMU module with CAN, USB and UART output (ICM42688-P, GD32F303)](q1anwan-gy-h1.md): Schematic, fabrication files and firmware for a six-axis ICM42688-P IMU board that sends EKF quaternions or raw data over CAN, USB or UART at up to 1 kHz.
- [tof_receiver: ESP32 four-channel VL53L0X distance reader for ROS 2, AIM Robotics, 2026](unnc-aim-26rc-r2-tof-receiver.md): ESP32 firmware and a ROS 2 node that read four VL53L0X distance sensors through a TCA9548A multiplexer and publish distance and health on one topic.

## Supercapacitors

- [Adernal: STM32G474 supercapacitor controller and capacitor bank, NOMAD member, 2024](zhuax0-robomastersupercapctrller-adernal.md): STM32G474 four-switch buck-boost supercapacitor controller rated 200 W, with an 11-cell 2 kJ bank, board files, firmware, simulations and documented control loop flaws.
- [CUMT Cubot bidirectional supercapacitor board (STM32F334), 2023](riven-huang-cumt-robomaster-supercap.md): Bidirectional buck-boost supercapacitor board with 200 W maximum charge power, STM32F334 firmware, PCB project and Gerbers, by CUMT team Cubot for swerve infantry and hero robots.
- [G431_COT_DEMO: STM32G431 constant on-time converter firmware, Stellaris (GUT)](donotfreeze-g431-cot-demo.md): STM32G431 demo firmware for constant on-time, constant-voltage converter control on the Supercap Control Board Plus, with notes on timer polarity, dead time and startup.
- [OPEN_SUP_CUP: two-phase buck-boost supercapacitor controller, GUET Evolution, RM2024](suifengyingzhu-open-sup-cup.md): RM2024 two-phase bidirectional buck-boost supercapacitor controller from GUET Evolution: PCB files, manuals, PC tool and test data, 20 A continuous, no firmware source.
- [PowerControl: Python GUI simulator for buck-boost and supercapacitor power control](1772631792-powercontrol.md): Python GUI simulator of a four-switch buck-boost converter that compares PID with cascaded PI control and models supercapacitor peak shaving for RoboMaster vehicle loads.
- [PSP_supercapacitor: two-phase supercapacitor controller, Pacific Spirit (UBC), RM2024](wele0612-psp-supercapacitor.md): Robot-tested RM2024 supercapacitor controller from Pacific Spirit (UBC): STM32G474 firmware with CAN, a PCB project on OSHWHUB and a Chinese technical report.
- [Purdue supercapacitor controller with 4-switch DC-DC converter](hydrogenrb-purduermsupercap.md): Known problems and fixes from the issue threads of HydrogenRb/PurdueRMSuperCap.
- [RM2023-SuperCapacitor: bidirectional supercapacitor controller, HKUST ENTERPRIZE, 2023](hkustenterprize-rm2023-supercapacitor.md): KiCad boards and design notes for HKUST's 2023 STM32F334 bidirectional buck-boost supercapacitor controller and 11-cell bank, without firmware.
- [RM2024 Supercapacitor Controller: KiCad boards and STM32F334 firmware, HKUST ENTERPRIZE](hkustenterprize-rm2024-supercapacitorcontroller.md): KiCad boards and C++ firmware for an STM32F334 four-switch buck-boost supercapacitor controller, by HKUST ENTERPRIZE for the 2024 season.
- [RM2025 supercapacitor controller on STM32G4 with FMAC current loop (IMCA, Wuyi University)](wuhuzzk-rm2025-supercapcontroller-g4-fmac.md): Four-switch buck-boost supercapacitor controller (200 W continuous, 400 W peak) with STM32G4 firmware, a 100 kHz FMAC current loop, board design and Matlab tuning method.
- [RM2025 supercapacitor controller with wireless charging, ENTERPRIZE (HKUST), 2025](hkustenterprize-rm2025-powercontrolboard-wirelesscharging.md): KiCad 8 boards, field firmware and reports for ENTERPRIZE's 2025 STM32G474 supercapacitor controller with peak-current control and wireless charging.
- [SC5.5 supercapacitor controller board, PnX (HKUST Guangzhou), RoboMaster 2025](hkustgz-robomaster-pnx-rm25-sc5-5-opensource.md): STM32G474 buck-boost supercapacitor controller from PnX (2025) with PCB, firmware and test data; the board ran at a regional, but the published firmware is only bench-tested.
- [SP_Ultra_CAP: supercapacitor controller, Shanhai Mas (Hebei Univ. of Technology), 2023](sirius-rx-sp-ultra-cap.md): Altium boards, STM32G474 firmware, Simulink models and report for a 76 x 76 mm, 200 kHz supercapacitor controller and ESC hub; each board needs current calibration.
- [Storm Super Capacitor: STM32G474 supercapacitor firmware reworked from HKUST 2025](futang0416-storm-super-capacitor.md): STM32G474 firmware for a four-switch buck-boost supercapacitor controller, reworked from the HKUST 2025 design, with a Keil project but no schematic or PCB.
- [Supercap V2: V2.1 supercapacitor controller with TI C2000 and GaN FETs](lvy-xie-supercap-v2.md): V2.1 supercapacitor controller with TI C2000, GaN four-switch buck-boost, full board files and average-current firmware; no test results published.
- [SuperCap_Control: STM32G474 supercapacitor controller firmware, Alliance (NJUST), 2026](alliance-hardware-supercap-control.md): STM32G474 firmware for a supercapacitor board with PID current and power loops, CAN power targets and fault protection; no hardware files.
- [SuperCap_GKD: STM32F334 supercapacitor controller, GKD (UCAS), RM2025](gkd-rm-lab-supercap-gkd.md): RM2025 supercapacitor controller from GKD, based on the HKUST design, with STM32F334 firmware, KiCad boards, a calibration spreadsheet and bring-up steps.
- [SuperCapControl: two-board RoboMaster supercapacitor controller (team not stated, 2022)](rodeson-supercapcontrol.md): Two-board STM32 supercapacitor controller from 2022 with a four-switch buck-boost stage, cascaded PID power control, CAN link and on-board OLED tuning.
- [WEILAI_SuperCap_software: supercapacitor module firmware, Future (Qingdao University), 2026](www666www6661-weilai-supercap.md): STM32G474 firmware from Qingdao University for a three-phase bidirectional buck-boost supercapacitor module, with a documented CAN protocol but no board files or build guide.

## Wireless charging

- [Wireless charging transmitter firmware (STM32G474, LCC-S), SJTU Jiaolong, RM2026](sjtu-robomaster-team-wireless-charging-transmitter.md): STM32G474 firmware for an RM2026 wireless charging transmitter with a Qi-based feedback link and foreign object detection; no hardware files or receiver code.
