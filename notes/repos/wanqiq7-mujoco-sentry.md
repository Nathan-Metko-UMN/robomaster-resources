# Mujoco_Sentry: MuJoCo sentry simulator that runs the full robot firmware, RMUC 2026 map

<!-- source: https://github.com/Wanqiq7/Mujoco_Sentry -->
<!-- section: autonomy/simulation -->
<!-- about: Linux MuJoCo simulator that runs a sentry's full XRobot firmware in 1 kHz lockstep, with an RMUC 2026 map, simulated MID360 LiDAR and ROS 2 Jazzy navigation. -->

Linux simulator for a sentry robot. It runs a complete XRobot-generated firmware application in its own process, in lockstep with MuJoCo at 1 kHz. It offers a desktop window, headless and ROS modes, plus a simulated MID360 LiDAR. The team is not named, and contact is not calibrated to a real robot.

[Repository](https://github.com/Wanqiq7/Mujoco_Sentry) · Python · license: MIT · last change 2026-12-23

## What you need

- Linux; the packaged build is tied to the host glibc, kernel and architecture
- MuJoCo (version not stated in the README)
- XRobot firmware and dependencies, fetched by `scripts/restore-firmware.bash`
- Default LiDAR backend: NVIDIA GPU of class sm_89 with a compatible driver, using Warp and CUDA
- No NVIDIA GPU: use the CPU LiDAR backend, `--lidar-backend cpu`
- ROS 2 Jazzy, only for navigation work
- Optional gamepad for manual driving

## Build and run

1. After the first checkout, run `./scripts/restore-firmware.bash` to restore the matching firmware and dependencies.
2. Follow `QUICKSTART.md` for the first build, incremental builds and deployment. A `build.bash` script is in the top folder.
3. Start the default template ground and ramp scene with `./run.bash`. Add `--lidar-backend cpu` if there is no supported NVIDIA GPU.
4. Load the competition map with `./run.bash --scene rmuc-2026`.
5. Run without a display: `./run.bash --scene flat --headless --no-lidar --duration 10`.
6. Run the 13 degree slope drift check: `./run.bash --headless --duration 10 --slope-angle 13 --chassis-spin -6 --check`.
7. Run the regression tests: `ctest --test-dir build --output-on-failure`.
8. For ROS 2 Jazzy navigation, use the build, install and launch commands in `scripts/ros-readme.md`.

## Where things are

| Path | What is there |
|---|---|
| [`QUICKSTART.md`](https://github.com/Wanqiq7/Mujoco_Sentry/blob/main/QUICKSTART.md) | First build, daily builds, launch options, reset and standalone deployment |
| `native/README.md` | Project layout and developer notes |
| `native/full/README.md` | Explanation of the complete closed loop and its separate tests |
| `scripts/ros-readme.md` | Build, install and launch commands for ROS 2 Jazzy navigation |
| `config/simulation.yaml` | Simulation settings, including `lidar-enabled` |
| `config/launch.yaml` | Launch settings, including `gamepad.enabled` |
| `assets/worlds/scenes.yaml` | Scene geometry entries and default spawn poses |
| `assets/lidar/SOURCE` | Origin, pinned version and checksums of the LiDAR scan data |
| [`firmware.revision`](https://github.com/Wanqiq7/Mujoco_Sentry/blob/main/firmware.revision) | By its name, the pinned firmware revision; the README does not describe it |
| [`training/`](https://github.com/Wanqiq7/Mujoco_Sentry/tree/main/training) | Folder not described in the README |

## Good to know

- Wheel-ground contact uses ellipsoid wheels, the implicitfast integrator and an elliptic friction cone. Default values come from simulation comparisons, not from measured wheel load or compression on a real robot.
- The slope check passes if net drift is under 4 cm and fitted drift speed is under 4 mm/s on a 13 degree slope. These are pass limits; the README gives no measured results.
- The simulated MID360 scans at 10 Hz with 24,000 rays per frame and a 0.1 to 40 m range. It is an ideal single-return model without material reflectivity or intensity. ROS mode samples in 10 ms segments.
- Displayed chassis power is a prediction from wheel torque and speed: 2.78 W static loss plus motor losses. It assumes braking energy returns to the bus and excludes the gimbal, so it is not a measured supply value.
- The operator can control the chassis, gimbal and folding mechanism. There is no weapon control and no vision target input, so gimbal vision mode falls back to the right stick.
- Simulation settings are separate from the firmware YAML, which is not read at runtime. Control strategy comes from the firmware's generated entry point, and the launchers do not accept overrides of shared parameters.
- When reusing an older scene XML, add `--rebuild-xml` to update contact settings and add the MID360 site. The program stops with an error if terrain parameters do not match.
- The README does not explain how to swap in another robot. It only says `--model-dir` accepts another CAD set with the same assembly. The wheel type is not named, though rollers are modeled.
- MIT license; the LiDAR scan data is also MIT, and a `licenses/` folder is included. The repository was created 2026-12-09 and last changed 2026-12-23, with 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
