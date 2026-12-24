# hik_camera: Hikvision camera node for ROS 2 Humble (Duxing, Xi'an Jiaotong University)

<!-- source: https://github.com/What410802/hik_camera -->
<!-- section: vision/camera-calibration -->
<!-- about: ROS 2 Humble node that publishes Hikvision camera frames to `/image_raw`, with settings as ROS 2 parameters, automatic reconnection and a reported rate above 160 FPS. -->

A ROS 2 Humble node that reads frames from a Hikvision industrial camera and publishes them to `/image_raw`. Camera settings are exposed as ROS 2 parameters, and the node reconnects after a dropout. It is a camera driver only, with no detection or auto-aim code described. Indexed under team Duxing.

[Repository](https://github.com/What410802/hik_camera) · C · Du Xing (Xi'an Jiaotong University) · license: not stated · last change 2025-10-11

## What you need

- Hikvision camera supported by the MVS SDK (model not stated)
- Ubuntu 22.04
- ROS 2 Humble
- Recent gcc/g++ and make
- `rosdep` for package dependencies
- Hikvision MVS SDK (an `MVS/` folder is in the repository)
- zsh, implied by the `.zsh` scripts

## Build and run

1. Put the package folder `hik_camera` in the `src` folder of your ROS 2 workspace.
2. From the workspace root, run `rosdep install --from-paths src -y --ignore-src`.
3. Make the scripts executable if needed, then build with `src/hik_camera/build.zsh`.
4. Start the node with `source src/hik_camera/launch.zsh`.
5. To view images in `rviz2`, set the `/image_raw` subscription QoS to "Best Effort" and change the `rviz2` frame rate to a suitable value.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/What410802/hik_camera/blob/master/README.md) | English and Chinese usage and code structure; the closing notes on problems are partly in Chinese |
| [`src/`](https://github.com/What410802/hik_camera/tree/master/src) | Node source, including the `HikCameraNode` class |
| [`launch/`](https://github.com/What410802/hik_camera/tree/master/launch) | ROS 2 launch files |
| [`build.zsh`](https://github.com/What410802/hik_camera/blob/master/build.zsh) | Recommended build script |
| [`launch.zsh`](https://github.com/What410802/hik_camera/blob/master/launch.zsh) | Script to source to start the node |
| [`MVS/`](https://github.com/What410802/hik_camera/tree/master/MVS) | Hikvision MVS SDK folder |
| [`CMakeLists.txt`](https://github.com/What410802/hik_camera/blob/master/CMakeLists.txt) | Build configuration |
| [`package.xml`](https://github.com/What410802/hik_camera/blob/master/package.xml) | ROS 2 package manifest and dependencies |

## Good to know

- The author reports more than 160 FPS at default resolution, both on the command line and in `rviz2`. The camera model, resolution and computer are not given.
- Exposure time, gain, frame rate and pixel format are set through ROS 2 parameters. The node also publishes values read from the camera, such as serial number and actual frame rate.
- The README notes that frame rate cannot be changed while the node runs. Forcing a reconnect to apply settings was tried, but hardware frame rate fell to about 80 FPS, so that code is only kept as a comment.
- Pixel format is set through the SDK when the camera starts or restarts, not converted per frame. Only formats in the `image_encodings_2_MvGvspPixelType` table in the source are supported.
- Frames are fetched with `MV_CC_GetOneFrameTimeout` into the ROS message `data` field. Uncomment the `TIMING_ON` macro at the top of the source file to print the time each stage takes.
- After certain header files were included, the build needed an empty `config` folder in the package root, which Git does not keep. The README proposes having `build.zsh` create it; check this if the build fails.
- The English README section misspells the package folder as `hik_comamera` and omits `src/` from the script paths. The Chinese section has the correct paths, used in the steps here.
- The README does not mention camera calibration, hardware triggering or multiple cameras.
- No license is stated, so ask the author about reuse terms. The repository was created on 2025-10-07 and last changed on 2025-10-11.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
