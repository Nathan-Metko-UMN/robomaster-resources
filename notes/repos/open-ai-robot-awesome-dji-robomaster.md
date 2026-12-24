# Short 2019 link list for the RoboMaster S1

<!-- source: https://github.com/open-ai-robot/awesome-dji-robomaster -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of open-ai-robot/awesome-dji-robomaster. -->

Nine links: DJI's S1 programming guide, tutorial videos, app page and forum, a partial Chinese list of the onboard Python functions, and a YouTube review. Last updated October 2019, but DJI's guide and video pages still open.

[Repository](https://github.com/open-ai-robot/awesome-dji-robomaster) · license: not stated · last change 2019-10-24

## Known problems and fixes

- **Can the RoboMaster S1 be controlled from a PC over WiFi or use third-party Python modules?** Not as of 2019, per users: no remote SDK, no outside Python modules, and uploaded Python cannot start at power-on, only be triggered remotely. Users' reports, not a DJI statement. ([issue 2](https://github.com/open-ai-robot/awesome-dji-robomaster/issues/2))
- **What hardware access does the S1 offer for adding your own controller or power supply?** An S1 owner reports a UART port, S-BUS and PWM ports; UART for control and PWM as GPIO were untested. The motion controller is an NXP RT1021. He had no protocol for the smart battery, so another supply would have to feed in ahead of the board's voltage regulator. ([issue 2](https://github.com/open-ai-robot/awesome-dji-robomaster/issues/2))
- **Can the S1 only be programmed graphically, or is there a C/C++ library?** No C/C++ library is named in the thread. The reply points to DJI's guide: https://www.dji.com/robomaster-s1/programming-guide. Issue 2 notes that the S1 manual (page 41) and FAQ say Python is supported as well as Scratch. ([issue 5](https://github.com/open-ai-robot/awesome-dji-robomaster/issues/5))
- **Is there a RoboMaster model whose motion controller can be driven by a third-party controller?** A user who bought the RoboMaster EP says its motion controller allows UART access. They think the S1 hardware is the same and proposed flashing EP firmware onto an S1; suggested, not confirmed. ([issue 1](https://github.com/open-ai-robot/awesome-dji-robomaster/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
