# RobStride Product_Information: RS and EL joint motor manuals, specs, prices and STEP files

<!-- source: https://github.com/RobStride/Product_Information -->
<!-- section: parts/motors -->
<!-- about: Official RobStride joint motor documents: spec and price table for RS00 to RS06, English and Chinese manuals, STEP models, CANopen files and OTA update scripts. -->

Official document repository from the motor maker RobStride Dynamics (Beijing) for its integrated geared joint actuators. It holds a spec and price table, English and Chinese PDF manuals, STEP models, CANopen files and firmware update (OTA) scripts. It is not a RoboMaster robot project.

[Repository](https://github.com/RobStride/Product_Information) · Python · license: not stated · last change 2026-12-23

## What you need

- RobStride actuator: RS00 to RS06, RS02-IP67, RS10P or EL05
- Supply at 48 V rated (RS01: 36 V)
- Allowed voltage: 24-60 V for RS00/RS02, 24-48 V for RS01, 15-60 V for RS03 to RS06
- CAN 2.0 or CAN FD bus; each has its own manual set
- Aluminum heat sink to reach the rated torque
- Python for the scripts in `OTA/`; version and libraries not stated

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RobStride/Product_Information/blob/main/README.md) | Bilingual selection table: price, torque, voltage, speed, weight and reduction ratio for RS00 to RS06 |
| [`Product Literature/CAN2.0/`](https://github.com/RobStride/Product_Information/tree/main/Product%20Literature/CAN2.0) | English manuals and STEP models for RS00 to RS06, RS02-IP67, RS10P (folder `10P`) and EL05 |
| [`Product Literature/CANFD/`](https://github.com/RobStride/Product_Information/tree/main/Product%20Literature/CANFD) | English CAN FD manuals and STEP models for RS00, RS02 to RS06 and RS10P; no RS01 or EL05 |
| [`Product Literature/canopen/`](https://github.com/RobStride/Product_Information/tree/main/Product%20Literature/canopen) | `driver_v1.1.eds` device file and an English CODESYS configuration guide; the CANopen DS402 protocol PDF exists only in the Chinese folder |
| [`Product Literature/powerBoard/`](https://github.com/RobStride/Product_Information/tree/main/Product%20Literature/powerBoard) | Power supply board V1.3: English instructions and STEP model |
| [`Product Literature/dischargeModule/`](https://github.com/RobStride/Product_Information/tree/main/Product%20Literature/dischargeModule) | Discharge module: English manual V1.0 and STEP model |
| [`Product Literature/canhub/`](https://github.com/RobStride/Product_Information/tree/main/Product%20Literature/canhub) | STEP model of the CAN hub, V03; its USB CAN hub manual exists only in the Chinese folder |
| [`OTA/`](https://github.com/RobStride/Product_Information/tree/main/OTA) | `OTA.py`, `FDOTA.py` and the update protocol PDF in English and Chinese |
| [`CH341SER.exe`](https://github.com/RobStride/Product_Information/blob/main/CH341SER.exe) | Windows installer, by its name the driver for a CH341 USB-serial chip; the README does not mention it |

## Good to know

- Small models (rated / peak torque, weight, price): RS05 1.8 / 5.5 Nm, 191 g, 499 RMB; RS00 5 / 14 Nm, 310 g, 598 RMB; RS01 7 / 17 Nm, 380 g, 599 RMB; RS02 7 / 17 Nm, 380 g, 699 RMB; RS02-IP67 same torque, 490 g, 999 RMB.
- Large models (rated / peak torque, weight, price): RS06 11 / 36 Nm, 621 g, 849 RMB; RS03 21 / 60 Nm, 900 g, 999 RMB; RS04 40 / 120 Nm, 1420 g, 1199 RMB.
- No-load speed, +/-10%: RS03 195 rpm, RS04 200 rpm, RS00 and RS01 315 rpm, RS02 410 rpm, RS05 and RS06 480 rpm. Reduction ratio is 10:1 on RS00, 7.75:1 on RS01, RS02 and RS05, and 9:1 on RS03, RS04 and RS06.
- Rated torque depends on cooling. RS04 gives 40 Nm at 50 rpm on a 345 x 345 mm aluminum heat sink but 35 Nm on a 220 x 200 mm one. The other models are rated at 100 rpm.
- All README models have two magnetic encoders except RS01, which has one. Only RS02-IP67 has a stated IP rating. Gears are machined steel; operating range is -20 to 50 C.
- The README table is dated 2026-07-13 and omits RS10P and EL05. Newer Chinese spec PDFs sit at the top level: RS series 2026-12-08 and EL series 2026-09-22. Check prices and specs there.
- The README's manual and STEP links use old paths and will likely fail: files now sit in `CAN2.0` and `CANFD` subfolders, some under newer names. Browse the folders instead.
- Several Chinese manuals are newer than the English ones, for example the RS02 CAN 2.0 manual: October 2026 in Chinese, July 2026 in English. The power board manual is V1.6 in Chinese and V1.3 in English.
- The README gives no wiring, control code or steps for the OTA scripts, and the file list shows no motor control library. No license is stated. This note is based on the README and file list; the PDFs were not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
