# uav_racer: ROS ring-racing drone code for the 2022 RoboMaster UAV simulator contest

<!-- source: https://github.com/ILovewin/uav_racer -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS code that flies a simulated drone through rings in the 2022 RoboMaster UAV contest, using camera ring detection, depth-based 3D waypoints and proportional velocity control. -->

ROS packages that fly a simulated drone through a course of rings in DJI's 2022 autonomous drone racing simulator. They find rings in camera images, convert them to 3D waypoints and send velocity commands. It runs only in simulation as documented. The author's team is not stated.

[Repository](https://github.com/ILovewin/uav_racer) · CMake · 2022 · license: not stated · last change 2023-09-24

## What you need

- Windows PC to run the simulator (recommended by the README for best performance)
- Linux machine with ROS 1 and catkin (ROS and Linux versions not stated)
- Network connection between the two machines
- RoboMaster IntelligentUAVChampionshipSimulator, including its roswrapper
- tf2_ros
- airsim_ros_pkgs (message types used for velocity commands)

## Build and run

1. Set up both machines by following the official guide at https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator.
2. On Windows, run `ipconfig` and note the IPv4 address of the correct network adapter.
3. Start `launcher.exe` in the simulator folder, enter that IPv4 address, then enter `0` to select the mode.
4. On Linux, run `cd /path/to/IntelligentUAVChampionshipSimulator/roswrapper`, then `./simulator.sh <simulator IP>`, using the same address as in the launcher.
5. In the `uav_racer` folder, run `catkin_make`. If it stops with `Invoking "make -j8 -l8" failed`, run it once more.
6. Run `source devel/setup.bash`, or the setup file in `devel` that matches your shell.
7. Run `roslaunch planner run.launch`.
8. To shut down, exit the roswrapper first and then close the simulator.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ILovewin/uav_racer/blob/main/README.md) | Setup steps, coordinate transform explanation and an experimental PID controller listing (Chinese) |
| `src/planner` | Matches detected points to reference waypoints and publishes velocity commands; holds the main launch file `run.launch` |
| `src/basic` | Subscribes to drone images and pose, processes images, converts depth pixels to 3D and publishes detected waypoints |
| `src/keybd_ctl` | Keyboard control for takeoff, landing and movement in the simulator |

## Good to know

- Start order matters: if the roswrapper starts before the simulator, topics carry no data. Closing the simulator before the roswrapper makes the simulator hang.
- The current speed controller is proportional only, with a maximum speed of 10.0 and a minimum of 8.0 (units not stated).
- The README lists a PID version with separate gains per axis and speed limits of 8.4 to 11.4. In tests its course time was about the same as the original, but it was less stable and still needs tuning.
- With the PID version, the author advises updating the controller parameters after each ring so that accumulated error does not carry over.
- Takeoff speed can also be tuned. The original code sets only vertical (z) velocity at takeoff; the rewritten code adds an x velocity of 1.
- A ring's pixel position and depth become a 3D point using intrinsics from `airsim_node/drone_1/front_center/Scene/camera_info`. The code stores depth as x, not z as in the README's formula. tf2 then relates the `cam3d` and `map` frames.
- The planner relies on reference waypoints, so a different course would probably need new ones. The README does not say where they are stored or how to change them.
- The README gives no lap times, ring detection accuracy or details of the detection method, and does not mention flight on a real drone.
- No license is stated, so ask the author about terms before reusing the code. The last change was in September 2023.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
