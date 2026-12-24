# Go SDK for RoboMaster S1 and EP, built on DJI's Unity Bridge library

<!-- source: https://github.com/brunoga/robomaster -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of brunoga/robomaster. -->

Controls the chassis, gimbal and blaster and reads video, gamepad, battery and SD card over Wi-Fi. No EP arm or gripper module and little documentation. Runs on Windows, macOS, iOS and Android, plus Linux via Wine. Last release August 2024.

[Repository](https://github.com/brunoga/robomaster) · Go · license: Apache-2.0 · last change 2025-05-18

## Known problems and fixes

- **S1 will not connect; finder package times out because readFromUDP never finds the robot (tried with and without antenna).** In AP mode the robot does not broadcast, so the finder times out. Connect directly to the robot wifi and use the NewWifiDirect function in client.go. Router mode reportedly never worked; use AP mode direct connection. Confirmed working. ([issue 10](https://github.com/brunoga/robomaster/issues/10))
- **go run example crashes: g++/ld link errors, 'DSO missing from command line', undefined refs to inflateEnd and lzma.** Author added the missing link libraries. Root cause was a hand-compiled ffmpeg under the user's Downloads dir: remove it and clear its PATH and library references, then reinstall libavcodec, libswscale, libavutil via apt. Confirmed fixed. ([issue 1](https://github.com/brunoga/robomaster/issues/1))
- **After uploading SDK files on Windows, S1 no longer connects over wifi (SSID visible) and boots with one chime instead of two.** The uploaded binary lacked execute permission. Run 'adb shell chmod 755 /data/dji_hdvt_uav' then reboot. Confirmed: two chimes return and wifi connects normally. ([issue 4](https://github.com/brunoga/robomaster/issues/4))
- **Building robomaster-control on M1 Mac fails: panic cannot load Unity Bridge library, dlopen unitybridge no such file.** The unitybridge library ships with DJI's discontinued RoboMaster desktop app, not the repo. Obtaining a copy of the old Mac app supplied the file and the build then worked. Self-confirmed; DJI no longer links that app. ([issue 9](https://github.com/brunoga/robomaster/issues/9))
- **How to enable the external SDK on a RoboMaster S1 (unsure what to change).** Apply the author's S1 SDK hack (zip distributed from his own site). He states there is no known minimum firmware and it also works on the latest firmware. A plain S1 cannot use the external SDK without it. ([issue 3](https://github.com/brunoga/robomaster/issues/3))
- **Python socket TCP connect to S1 at 192.168.2.1:40923 fails. Do I need to modify the hardware?** Yes. The stock S1 does not support the external SDK, so it must be hacked before any external TCP or SDK connection will work. ([issue 7](https://github.com/brunoga/robomaster/issues/7))
- **How to use a python API like rm_ctrl.PIDCtrl() or get_battery_percentage() from a PC or Raspberry Pi?** That code is the robot's internal API and will not run from outside. Use the separate external SDK (robomaster-dev readthedocs). This Go repo is unrelated to the Python SDK; the internal API only runs on the robot itself. ([issue 6](https://github.com/brunoga/robomaster/issues/6))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
