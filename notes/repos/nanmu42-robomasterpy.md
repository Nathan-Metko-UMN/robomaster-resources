# RoboMasterPy: community Python client and app framework for the EP

<!-- source: https://github.com/nanmu42/robomasterpy -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of nanmu42/robomasterpy. -->

Wraps the EP plain-text protocol for chassis, gimbal, blaster, LEDs, video and telemetry, but not the arm or gripper. Adds a multi-process app framework. Samples: keyboard driving and an OpenCV ball goalkeeper. Last PyPI release: 2020.

[Repository](https://github.com/nanmu42/robomasterpy) · Python · license: MIT · last change 2026-11-09

## Known problems and fixes

- **ConnectionRefusedError: [Errno 61] Connection refused when connecting to a RoboMaster S1** The S1 is not supported. DJI enables the TCP API (SDK) only on the RoboMaster EP, and the library cannot work around that. Issue 13 has the same answer for IP discovery timeouts and refused connections. ([issue 4](https://github.com/nanmu42/robomasterpy/issues/4))
- **Code stopped working after an EP firmware update around March 2022** Another user also could not get the plain-text protocol, which this library uses, to work on the latest firmware, and read that the binary protocol is now recommended. The owner saw no major change in the docs and advised checking connection error logs. Cause not confirmed. ([issue 22](https://github.com/nanmu42/robomasterpy/issues/22))
- **Framework does not run on Windows because signal.sigwait is only available on Unix** The owner closed the issue via pull request 26, which its poster says makes the library work on Windows. Use a version that includes it. Older versions of framework.py call signal.sigwait((signal.SIGINT, signal.SIGTERM)), which fails on Windows. ([issue 25](https://github.com/nanmu42/robomasterpy/issues/25))
- **How to control the EP robotic arm or gripper, which RoboMasterPy does not support?** Use Commander.do() to send any command the library lacks, following the robotic arm section of DJI's plain-text protocol API docs. The owner has no arm hardware, so there is no tested built-in support. ([issue 6](https://github.com/nanmu42/robomasterpy/issues/6))
- **Does robomasterpy run on ARM computers and Ubuntu 20.04?** The owner says Ubuntu is fine. On ARM, try pip first, but you may have to build wheels yourself. OpenCV is not installed for you; install it separately with pip or conda. ([issue 19](https://github.com/nanmu42/robomasterpy/issues/19))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
