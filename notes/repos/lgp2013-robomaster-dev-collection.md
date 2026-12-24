# RoboMaster Development Collection: S1 and EP notes, project survey and demo scripts

<!-- source: https://github.com/lgp2013/robomaster-dev-collection -->
<!-- section: s1-ep/projects -->
<!-- about: Notes and Python demo scripts for the DJI RoboMaster S1, EP and EP Core: a survey of 10 open-source projects, custom audio options and PC SDK connection tests. -->

A small collection of notes and Python demo scripts for DJI's RoboMaster S1, EP and EP Core education robots, published by GitHub user lgp2013. It covers a survey of 10 open-source projects, custom audio, and SDK connection tests. It is not code for a competition robot.

[Repository](https://github.com/lgp2013/robomaster-dev-collection) · license: MIT · last change 2026-06-03

## What you need

- DJI RoboMaster S1, EP or EP Core robot
- RoboMaster app with its Python editor, for the scripts in `examples/app_python/`
- PC with Python and DJI's `robomaster` package, for the PC SDK scripts (versions not stated)
- A robot whose SDK service is reachable from the PC, for the PC SDK scripts

## Build and run

1. App route: copy the contents of a file from `examples/app_python/` into the Python editor of the RoboMaster app and run it there.
2. Start with `sound_check.py`, which plays built-in sounds without moving the robot. Then try `custom_audio_slots_probe.py`, which looks for custom audio slots in the app project.
3. Before motion scripts such as `waist_dance_with_music.py`, clear the space around the robot and be ready to stop the program.
4. PC route: find the robot on the shared Wi-Fi network with `python examples/pc_sdk/scan_sta_robot.py --timeout 30`.
5. Test the connection with `python examples/pc_sdk/demo_get_version.py --conn-type sta --local-ip <PC IP> --robot-ip <robot IP>`.
6. Make a test sound with `python examples/pc_sdk/generate_test_wav.py --out demo1.wav`.
7. Play it with `python examples/pc_sdk/demo_play_audio_sdk.py --file demo1.wav --conn-type sta --local-ip <PC IP> --robot-ip <robot IP>`.

## Where things are

| Path | What is there |
|---|---|
| `docs/open-source-projects.md` | Survey of 10 RoboMaster-related open-source projects |
| `docs/robomaster-open-source-projects-report.md` | Full Markdown version of the Word survey report |
| `docs/sdk-connection-notes.md` | Connection diagnosis for the S1, shared Wi-Fi (STA) mode and the PC SDK, with conclusions |
| `docs/audio-and-music.md` | Options for custom sounds, music and the built-in musical notes |
| `examples/app_python/` | Scripts to paste into the RoboMaster app's Python editor |
| `examples/pc_sdk/` | PC SDK scripts for discovery, connection and audio playback |
| `reports/RoboMaster_OpenSource_Projects_Report.docx` | Original Word survey report |

## Good to know

- The author's S1 broadcast its IP address and serial number in shared Wi-Fi (STA) mode but did not open the PC SDK control port. The PC scripts are therefore mainly test entry points for an EP or EP Core, or for an S1 once the connection is fixed.
- The app's Python editor is the route the author has working on the S1. The README lists it for motion, lights, built-in sounds, visual recognition and line following.
- The README's example commands use the author's own addresses, 10.10.10.156 for the PC and 10.10.10.152 for the robot. Replace both with yours.
- ROS, simulation and third-party wrappers are named only as references for later algorithm and navigation work. The README lists no ROS or simulation code in this repository.
- The README does not give the Python version, the `robomaster` package version, robot firmware versions or installation steps.
- The author's documents and demos are under the MIT license. Surveyed third-party projects are linked, not copied, and keep their own licenses.
- This note is based on the README and the top-level file list. The survey, the connection notes and the scripts themselves were not read.
- The repository was created and last changed on 2026-06-03, and had 0 stars when indexed.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
