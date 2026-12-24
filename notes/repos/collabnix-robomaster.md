# RoboMaster S1 root guide and unofficial EP SDK patch

<!-- source: https://github.com/collabnix/robomaster -->
<!-- section: s1-ep/hacks -->
<!-- about: Known problems and fixes from the issue threads of collabnix/robomaster. -->

How to open a root ADB shell on the S1 and install the EP's SDK, giving text and binary connections and video. Use root.py_s1: the notes say the PDF's root script, also shown in the README, no longer works. The patch can break the robot.

[Repository](https://github.com/collabnix/robomaster) · Python · license: not stated · last change 2021-07-21

## Known problems and fixes

- **The S1 root code no longer works after the latest firmware update.** Recent firmware patched the exploit, so avoid updating. For ADB, use the micro USB next to the CAN bus port and SD card (not the serial micro USB), and restart the adb server so upload.sh works; confirmed. Splitting the filtered code string to dodge the check was suggested, not confirmed. ([issue 2](https://github.com/collabnix/robomaster/issues/2))
- **SDK hack works only briefly: first run succeeds, reruns time out until the robot is rebooted.** A newer version of the hack, linked on the DJI forum, was suggested to fix this. Suggested, not confirmed. ([issue 1](https://github.com/collabnix/robomaster/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
