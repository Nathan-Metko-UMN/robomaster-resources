# robowrap: simplified Python wrapper for the RoboMaster EP SDK, for students

<!-- source: https://github.com/MrDaviesKellett/robomasterWrapper -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of MrDaviesKellett/robomasterWrapper. -->

Wraps the EP SDK in simple calls such as move, detect and grab, grouped as robot.cam, robot.arm and robot.gun. Installs with pip, needs Python 3.14+, and uses the maintained robomaster-sdk-modern package instead of DJI's old SDK.

[Repository](https://github.com/MrDaviesKellett/robomasterWrapper) · Python · license: not stated · last change 2026-11-13

## Known problems and fixes

- **rm.left() moves the robot right and rm.right() moves it left** The fix in PR 4 maps left() to negative chassis y and right() to positive chassis y. A later reply says students still saw the directions inverted after running --upgrade, so test on your robot before relying on it. ([issue 1](https://github.com/MrDaviesKellett/robomasterWrapper/issues/1))
- **rm.gun.recenter() does nothing and hangs forever** The owner's fix (branch codex/fix-reported-controls-camera-s1, PR 4) adds a default timeout of 8.0 seconds and falls back to gimbal.moveto(pitch=0, yaw=0) if recenter does not report completion. No user confirmed it in the thread. ([issue 2](https://github.com/MrDaviesKellett/robomasterWrapper/issues/2))
- **Camera stream fails with AV/decode tracebacks, and cam.show() is missing** The owner's fix (PR 4) makes cam.frame() restart the stream and retry after repeated read or decode failures, and adds cam.show() as an alias. No user confirmed it in the thread. ([issue 3](https://github.com/MrDaviesKellett/robomasterWrapper/issues/3))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
