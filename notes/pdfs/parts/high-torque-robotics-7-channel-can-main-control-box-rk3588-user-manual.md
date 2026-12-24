# High Torque Robotics 7-channel CAN main control box (RK3588) user manual

<!-- source: https://github.com/Lain-Ego0/HighTorque-MiniDog -->
<!-- section: parts/compute -->
<!-- about: Vendor manual for an RK3588 robot control box with seven combined power and CAN motor ports, covering interfaces, wiring, ROS setup and a motor test. -->

Vendor manual for a robot control box from High Torque Robotics that combines an RK3588 Linux computer, a 7-channel CAN power board and an IMU. It comes from the HighTorque-MiniDog GitHub repository and is not written for RoboMaster or any season.

[Chinese PDF](https://raw.githubusercontent.com/Lain-Ego0/HighTorque-MiniDog/main/3.Document/7%E8%B7%AFCAN%E4%B8%BB%E6%8E%A7%E7%9B%92%E5%AD%90%E8%B5%84%E6%96%99/%E6%96%87%E6%A1%A3%E8%B5%84%E6%96%99/00%E3%80%817%E8%B7%AFCAN%E4%B8%BB%E6%8E%A7%E7%9B%92%E5%AD%90%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Repo](https://github.com/Lain-Ego0/HighTorque-MiniDog) · 19 pages · High Torque Robotics (company)

## Key points

- The box stacks three parts: an RK3588 core board (four A76 plus four A55 cores, 2.4 GHz, 6 TOPS NPU, 16 GB memory and 128 GB storage), a carrier board, and a power board with an IMU.
- Input is 24-50 V, with 48 V recommended, through an XT60 (2+4) connector. The box measures 140 x 82 x 40 mm with its case, or 134.8 x 77.3 x 21.3 mm without it.
- Seven XT30 (2+2) ports each carry motor power and CAN/FDCAN in one connector, with FDCAN rated at 5 Mbps. Separate XT30 outputs supply 48 V and 12 V.
- Other ports include three USB 2.0 hosts, one USB 3.0 host, HDMI, a TF card slot, three UARTs, four PWM, four GPIO, I2C, SPI, and a Mini-PCIe slot for WiFi or 4G. Expansion connectors are GH 1.25 mm.
- Two wired buttons split the power: the large one switches the motor outputs and the small one powers the RK3588 side. A steady red LED means the carrier board has power; a blinking blue LED means the system is running.
- The maker suggests keeping the factory Ubuntu 20.04 image with ROS Noetic. The SDK also needs the libserialport packages, is built with catkin build, and has a Python version covered in a separate document.
- Motor setup is done in a YAML file: number of CAN ports, serial ID, motor type (example 4438_30) and motor ID. IDs restart at 1 on every CAN port, and dof_type in the launch file must match the chosen YAML.
- The demo launch file motor_rerun.launch turns the motor slowly back and forth and prints its state. The SDK offers position, speed, torque, voltage and current modes, and is meant for the maker's own motors.
- Cautions: add a heatsink or fan to avoid thermal throttling, do not hot-plug power, serial or CAN connectors, and power the power board before the computer if external modules draw a lot.
- Gaps: the manual gives no current limit per port or in total, although it warns about maximum load. It is written for indoor lab use, so dust, water and interference protection are left to the user.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Size, voltage range, CAN speed and the three main boards |
| 3-4 | Numbered interface list and included cables |
| 4-5 | Software environment and dependencies |
| 5-7 | Wiring the power, buttons, motors and display |
| 8-9 | Power-on check, LEDs and power board layout |
| 10-13 | Getting and building the SDK |
| 14-15 | Motor configuration and launch file |
| 16-17 | Motor check and test program |
| 18-19 | Precautions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
