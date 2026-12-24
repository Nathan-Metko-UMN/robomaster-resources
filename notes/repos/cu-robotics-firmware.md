# CU Robotics firmware platform for Teensy 4.1

<!-- source: https://github.com/CU-Robotics/firmware -->
<!-- section: embedded/frameworks -->
<!-- about: Known problems and fixes from the issue threads of CU-Robotics/firmware. -->

Robot-agnostic firmware for a PJRC Teensy 4.1 instead of a DJI board. It talks to any device running hive. Make targets build, upload and test the code, and documentation is built on every merge to main. External libraries carry their own licenses.

[Repository](https://github.com/CU-Robotics/firmware) · C · CU Robotics (University of Colorado Boulder) · 2027 · license: MIT · last change 2026-12-23

## Known problems and fixes

- **Which conditions keep the motors disarmed, and why do they not move right after gimbal power comes on?** SafetyState blocks the motors on a transmitter fault, missing configuration, a slow loop or gimbal power off. After gimbal power comes on there is also a 3 s settling wait (GIMBAL_POWER_SETTLE_US), which restarts on each power cycle. See src/utils/safety_state.cpp. ([issue 257](https://github.com/CU-Robotics/firmware/issues/257))
- **Yaw reference reaches pi or -pi although DR16 stick output is capped to -pi/2 to pi/2.** Traced to long loop times, very likely caused by logging prints to serial. First suspicion was the reference governor. Keep serial prints out of the control loop. ([issue 116](https://github.com/CU-Robotics/firmware/issues/116))
- **Infantry left pitch motor (CAN 2, motor 2) is offline and gives no data.** Fixed by swapping the board; its CAN connection seemed intermittent or dead. ([issue 105](https://github.com/CU-Robotics/firmware/issues/105))
- **Pitch encoder light turns on and off when its cable is touched.** The Vin pin in the encoder cable was very loose; the fault was at the encoder end, not the yaw board. Replacing the cable fixed it. ([issue 104](https://github.com/CU-Robotics/firmware/issues/104))
- **Running make upload while hive is still running: Teensy prints "72/36 config packets" and fails to load.** Still open. Probably the same handshake bug as hive-rs issue 127 (44 of 38 packets, both sides wait). Look at CommsLayer::configure in src/comms/comms_layer.cpp and configure_teensy in hive. A second make upload only gave waiting for config. ([issue 231](https://github.com/CU-Robotics/firmware/issues/231))
- **What happens when DR16 receiver packets stop arriving?** A fail state was added in the "Add Safety Code" pull request. The timeout is 250 ms. ([issue 13](https://github.com/CU-Robotics/firmware/issues/13))
- **Do the estimators and controllers in src/controls depend on specific hardware classes?** Partly. Since #246 the estimators take yaw, pitch and feeder encoders and the IMU through EncoderSource and GyroSource. Motors and CAN are still tied in: estimators and controllers take a CANManager. Status at main 61a011b. ([issue 250](https://github.com/CU-Robotics/firmware/issues/250))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
