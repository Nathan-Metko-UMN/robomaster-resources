# tello-asyncio: async Python library for Tello EDU and RoboMaster TT drones

<!-- source: https://github.com/robagar/tello-asyncio -->
<!-- section: s1-ep/sdk -->
<!-- about: Known problems and fixes from the issue threads of robagar/tello-asyncio. -->

Awaitable Python 3.6+ control of flight, state, mission pads and video, with an OpenCV example and no required dependencies. Supports Tello SDK 2.0 and 3.0 (RoboMaster TT), but you must format the TT's EXT commands (LEDs etc.) yourself.

[Repository](https://github.com/robagar/tello-asyncio) · Python · license: LGPL-2.1 · last change 2023-12-22

## Known problems and fixes

- **Tello TT with the LED add-on: script hangs at "waiting for WiFi (TELLO)..." (version 2.1.0).** With the add-on fitted the network name starts with RMTT, not TELLO. Pass the prefix: wifi_wait_for_network("RMTT"). Confirmed on a Mac. The examples now ask for the prefix. ([issue 7](https://github.com/robagar/tello-asyncio/issues/7))
- **remote_control() times out, and later commands then show wrong responses and timeout errors.** The drone's rc command sends no response by design, but the library waited for one. The owner says it should be fixed in 2.1.2, so upgrade. On older versions the Python program had to be restarted to recover. ([issue 10](https://github.com/robagar/tello-asyncio/issues/10))
- **tello.stop() raises an error instead of making the drone stop and hover.** The drone answers "forced stop" rather than "ok", and the library treated that as an error. The owner fixed it in 2.1.3, so upgrade. ([issue 13](https://github.com/robagar/tello-asyncio/issues/13))
- **go_to between mission pads fails with "error No valid marker".** The target pad must be in view. Reported reliable: enable_mission_pads(), set_mission_pad_detection(MissionPadDetection.DOWN), take off, go to pad 1, then fly an offset from pad 1 (e.g. Vector(150, 0, 100)) to get near the next pad before targeting it. ([issue 4](https://github.com/robagar/tello-asyncio/issues/4))
- **video_opencv.py on Python 3.7: "Cannot add child handler, the child watcher does not have a loop attached"** Before Python 3.8, call asyncio.get_child_watcher() before starting an event loop in a worker thread. The "address already in use" error in the same example came from start_video() now connecting by default; pass connect=False if you connect separately. ([issue 8](https://github.com/robagar/tello-asyncio/issues/8))
- **How do you call the drone from rospy subscriber callbacks? run_coroutine_threadsafe never returned.** Workaround from the asker: the callback only stores the command in a class variable. The main asyncio loop checks it, awaits drone.send(command) if it is not empty, then clears it. ([issue 12](https://github.com/robagar/tello-asyncio/issues/12))
- **OpenCV video example prints "non-existing PPS 0 referenced", sometimes shows no window, and hangs at exit.** The h264 messages are likely normal until a key frame arrives. The missing window (about half of runs) was not solved. For the frozen window at exit, a user left out drone.stop_video() in the worker thread; the window then stayed responsive. OpenCV's UI must run in the main thread. ([issue 9](https://github.com/robagar/tello-asyncio/issues/9))
- **wifi_wait_for_network() fails on macOS: "iwgetid: command not found"** Early versions supported Linux only; the script continues, so join the drone's WiFi by hand first. macOS detection was added later (seen working in 2.1.0). Manual check: networksetup -getairportnetwork en0 (the interface may be en0 or en1). ([issue 2](https://github.com/robagar/tello-asyncio/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
