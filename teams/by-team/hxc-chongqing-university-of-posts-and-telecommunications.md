<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# HXC (Chongqing University of Posts and Telecommunications)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 5 links · China

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [HXC ESP32-S3 controller board, a low-cost Type A alternative](https://oshwhub.com/qingmeijiupiao/esp32robo) | electronics | Board under 50 RMB with the DJI Type A size and mounting holes: one CAN port, SBUS/DBUS input, six XT30/CAN motor ports, input up to 26 V. Arduino libraries drive M3508, M2006 and GM6020. An add-on board gives three more CAN ports. | HXC (Chongqing University of Posts and Telecommunications) · GPL-3.0 | [Repo notes: DJIMotorCtrlESP](../../notes/repos/cqupthxc-djimotorctrlesp.md) · [Code tour: DJIMotorCtrlESP](../../notes/code-tours/cqupthxc-djimotorctrlesp.md) · [Board code (GitHub)](https://github.com/CQUPTHXC/BoardA) · [DJI motor library for ESP32](https://github.com/CQUPTHXC/DJIMotorCtrlESP) · [3-channel CAN add-on board](https://oshwhub.com/qingmeijiupiao/can-kuo-zhan-ban) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [DJIMotorCtrlESP: ESP32 library for M3508, M2006 and GM6020 motors](https://github.com/CQUPTHXC/DJIMotorCtrlESP) | code | C++ Arduino library that runs DJI motors from an ESP32 plus one CAN transceiver. Has speed and position PID, CAN receive callbacks, examples, API docs and an ESP-IDF compatibility folder. | HXC (Chongqing University of Posts and Telecommunications) · GPL-3.0 | [Repo notes](../../notes/repos/cqupthxc-djimotorctrlesp.md) · [Code tour](../../notes/code-tours/cqupthxc-djimotorctrlesp.md) |
| [ESP32 libraries for the HXC team's Board A, including DJI motor control](https://github.com/CQUPTHXC/BoardA) | code | C++ modules for the team's ESP32 Board A under the Arduino framework, including CAN and Emm42 V5 closed-loop steppers, with a short ESP32 tutorial. The DJI motor library is also in PlatformIO and Arduino as DJIMotorCtrlESP. | HXC (Chongqing University of Posts and Telecommunications) · GPL-3.0 |  |
| [HXC DMMotorCtrl: C++ library for Damiao motors on ESP32](https://github.com/CQUPTHXC/DMMotorCtrl) | code | Drives Damiao (DM) motors over CAN from an ESP32 plus an external transceiver. Classes cover MIT, speed and speed-position modes, and a PID class adds position hold and position-to-torque mapping. | HXC (Chongqing University of Posts and Telecommunications) · GPL-3.0 |  |
| [HXC_CAN: CAN base class for ESP32](https://registry.platformio.org/libraries/qingmeijiupiao/HXC_CAN) `EN` | code | PlatformIO library with the standard CAN base class used by CQUPT's HXC team on ESP32. Published by the author of the DJIMotorCtrlESP and DMMotorCtrl libraries. | HXC (Chongqing University of Posts and Telecommunications) |  |
