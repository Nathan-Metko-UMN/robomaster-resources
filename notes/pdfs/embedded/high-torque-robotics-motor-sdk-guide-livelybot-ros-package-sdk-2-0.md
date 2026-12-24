# High Torque Robotics motor SDK guide (livelybot ROS package, SDK 2.0)

<!-- source: https://github.com/Lain-Ego0/HighTorque-MiniDog -->
<!-- section: embedded/drivers -->
<!-- about: Guide to High Torque Robotics' ROS/C++ motor SDK: YAML setup, control modes, example programs, zero setting and function list. -->

Guide to the ROS/C++ SDK that drives High Torque Robotics joint motors through a serial to CAN-FD communication board. Written for a biped robot and shared in the HighTorque-MiniDog repository. It is not a RoboMaster team document and names no season.

[Chinese PDF](https://raw.githubusercontent.com/Lain-Ego0/HighTorque-MiniDog/main/3.Document/7%E8%B7%AFCAN%E4%B8%BB%E6%8E%A7%E7%9B%92%E5%AD%90%E8%B5%84%E6%96%99/%E6%96%87%E6%A1%A3%E8%B5%84%E6%96%99/03%E3%80%81SDK%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/Lain-Ego0/HighTorque-MiniDog) · 17 pages · High Torque Robotics (company)

## Key points

- Of the packages under src, three matter most: livelybot_bringup (launch and scripts), livelybot_description (motor parameter YAML) and livelybot_serial (the core hardware SDK).
- Setup starts with dof_type in livelybot_description.launch. Supplied configs cover 1, 2, 6, 12, 20, 23 and 80 motors. Size it by the busiest CAN channel, not the total: one motor on CAN1 and three on CAN2 uses 6.
- The sample YAML uses serial device /dev/ttyACM*, baud rate 4000000 and CAN-FD; CAN 2.0B is the other bus option. It then lists boards, CAN ports per board and motors per port.
- Each motor entry has type, ID, name, and optional position limits (in turns) and torque limits (in Nm). The sample leaves both limits disabled, so turn them on yourself if you want that protection.
- Listed motor types are 5046 (20:1), 4538 (20:1), 5047 (36:1 or 9:1), 4438 (32:1 or 8:1) and 7136 (9:1). The sample entry is written 4438_30 although the list says 32:1, so check the code for the exact name.
- Control modes include position, velocity, torque, Q-axis voltage, Q-axis current, position-velocity with a torque cap, position-velocity with Kp/Kd, and position-velocity-acceleration (trapezoidal).
- The motion-control mode (control_type 9, the sample's setting) computes torque = position error x kp + velocity error x kd + feedforward torque, through pos_vel_tqe_kp_kd(). A second version, mode 12, is given the same formula.
- Motor calls only write to a buffer; nothing is sent until robot.motor_send_2() runs. The YAML control_type setting affects only fresh_cmd_int16(), not direct calls such as motor.position().
- The motor_rerun example loops at 200 Hz, drives half the motors one way and half the other with pos_vel_MAXtqe(0.2, 0.1, 10), and flips direction every 250 cycles.
- To set zero: power cycle the motors, run motor_set_zero.sh, wait for status output, then power cycle again. It passes only if every position reads below 0.01 in absolute value.
- stop() opens all three phases, while brake() shorts them to ground for damped braking. Neither returns motor status. A command timeout in ms can be set with set_motorout().

## Where to look

| Pages | Topic |
|---|---|
| 1 | Package layout and dof_type setup |
| 2-3 | YAML config: control modes, CAN boards, motor types, limits |
| 3-4 | Startup sequence and version readout |
| 5 | List of example programs |
| 5-8 | motor_rerun code walkthrough |
| 8 | Zero-setting procedure |
| 9-13 | Motor control functions, with units and signatures |
| 13-14 | robot.cc: IMU, joint states, limits, serial, errors |
| 14-15 | canboard.cc functions |
| 15-16 | canport.cc functions, saving and restoring parameters |
| 16-17 | lively_serial.cc: serial framing and CRC |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
