# Group 2 hardware technical report: DJI RoboMaster summer camp ground vehicle and M100 drone

<!-- source: https://github.com/eleboss/DJI_robomaster_car -->
<!-- section: electrical/main-boards -->
<!-- about: Summer camp report on a custom STM32F103 board, servo and motor drive, and multi-voltage power supply for a ground vehicle and M100 drone gripper. -->

Short electronics report by Group 2 at a DJI RoboMaster drone-themed summer camp, covering a ground vehicle and the gripper on a Matrice 100 drone. The text says 2016; the repository says 2017. It is not an RMUC robot, and the parts are dated.

[Chinese PDF](https://raw.githubusercontent.com/eleboss/DJI_robomaster_car/master/%E5%BC%80%E6%BA%90%E5%8F%82%E8%80%83/2%E7%BB%84%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6/2%E7%BB%84%E7%A1%AC%E4%BB%B6%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Repo](https://github.com/eleboss/DJI_robomaster_car) · 12 pages · Group 2, DJI RoboMaster summer camp

## Key points

- The group built one custom board around an STM32F103, combining the controller, motor drivers, CAN port, remote receiver port and power supply. Electrical isolation protects the controller from the motor side.
- The drone supplies 24 V, but its gripper servo is rated 8.4 V with a 1.5 A peak. An LM2596 buck converter (3 A output, 150 kHz switching, 1.23 V reference) steps the voltage down.
- Ground vehicle loads: the large geared arm servo takes 12-30 V at 3 A peak and runs straight from the 24 V battery. Two small gripper servos use 6 V at 1.5 A peak, and the encoder gearmotor for horizontal arm travel uses 8.4 V at 2 A peak.
- Servos get their own supply, and the main board carries only their signal lines. The stated reason is that unstable servo voltage can cause jitter or unintended movement.
- The power system provides 12 V, 8.4 V, 5 V and 3.3 V. AMS1117 and LM2940 regulators feed the low-voltage logic, where accuracy matters, and DC-DC buck converters feed the rest.
- The group reports almost no circuit faults in debugging. It still added Schottky diodes at the supply inputs and outputs and a pi filter on the main board supply, but gives no measurements.
- The chassis description is unclear: page 5 describes mecanum wheels on brushless encoder motors controlled over CAN, while page 11 says a driver chip printed as Tb6614FNG drives the four chassis motors. Check the schematic before reusing it.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Drone gripper supply and LM2596 buck circuit |
| 5-6 | Ground vehicle actuators, sensors and controller choice |
| 7-9 | Main board schematic, PCB layout and 3D view |
| 10-11 | Servo and motor drive circuits |
| 11-12 | Power supply rails, regulators and final filtering changes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
