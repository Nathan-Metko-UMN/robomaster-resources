# QIQI Vision Pitfall Handbook: onboard PC setup and auto-aim tuning (2024)

<!-- source: https://github.com/QHaoooLG/Robomaster_QIQI -->
<!-- section: vision/auto-aim -->
<!-- about: Practical notes on setting up a ROS2 Humble onboard computer and tuning the rm_vision auto-aim on an infantry robot, with target test steps. -->

Working notes from the RM-QIQI vision repository (team not stated), dated December 2024 and including 2024 season tuning. They cover setting up an Ubuntu 22.04 and ROS2 Humble onboard computer, then tuning the open-source rm_vision auto-aim (Chen Jun's code) on an infantry robot. The last section is unfinished.

[Chinese PDF](https://raw.githubusercontent.com/QHaoooLG/Robomaster_QIQI/resource/QIQI%E8%A7%86%E8%A7%89%E9%81%BF%E5%9D%91%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/QHaoooLG/Robomaster_QIQI) · 15 pages · QIQI · 2024

## Key points

- Tuning order: steady the measured muzzle speed over repeated shots and enter its average as the fallback constant, set the camera pose relative to the IMU, set the muzzle offsets, then shoot at still and moving targets. Muzzle speed is called the basis for all later accuracy.
- Still target: at about 2 m, adjust camera roll/pitch/yaw until shots land on the plate center. Then move the target to 3 m, 5 m and 1 m and adjust the air drag coefficient and camera pitch until all shots hit the plate.
- Spinning target: start at 2-3 m with slow spinning and check in Foxglove that all four predicted plates survive ten-plus turns. Reach about 80% hits at slow speed before trying fast spinning at 80 W.
- Close Foxglove and the debug image stream for live-fire tests. Both take up bandwidth or processing, and the debug stream is the usual cause of a high latency reading.
- Calibration check: the norm value in /detector/armors should match the real camera-to-plate distance in meters. An error of 0.2 m at 5 m (4%) is judged a bit large; aim for about 2%, more so with long focal length lenses.
- Check light bar corner points on every camera and at every new venue. A bad binary_thres value moves the corners off the bar edges, which makes the PnP distance wrong; exposure and this threshold are the main detection settings.
- Tune serial_driver timestamp_offset in small steps while plotting the tracker position x, until the curve stays between two level limits. When tuned, the blue predicted plate sits almost on the red computed plate in the Foxglove 3D view.
- Starting value for r_xyz_factor: take the range of measurement.x, divide by 4, square it, then divide by the smallest x magnitude. The example, 1.88 to 1.96, gives about 2e-4; fine-tune by hand if results are poor.
- The number classifier is weak on complex patterns such as the outpost and sentry icons. Photograph false detections and add them to the negative class of the training set.
- Setup traps: match the power supply to the board's voltage and current, check the CPU architecture before downloading packages, and install ros-humble-camera-calibration, not the similarly named parsers package that some tutorials give.
- x11vnc remote desktop over a network cable needs X11, not Wayland. Some onboard computers failed to boot after the switch, and the author says to give up on this method for those. The guide's 777 file permission and very short password are poor security.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Ubuntu install, basic software, building the auto-aim workspace, Foxglove |
| 3-6 | x11vnc remote desktop, autostart, black screen fix |
| 6-7 | ROS2 packages, rebuild habits, Windows to Ubuntu ping |
| 7-9 | Industrial camera calibration and where to put the result file |
| 9-10 | r_xyz_factor calculation, calibration accuracy check, scp file transfer |
| 11-12 | Infantry auto-aim tuning steps and pass criteria |
| 12-13 | Notes on how the rm_vision detector, tracker and Kalman filter noise terms work |
| 13-15 | 2024 season joint tuning with embedded control: parameters, muzzle offsets, target tests |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
