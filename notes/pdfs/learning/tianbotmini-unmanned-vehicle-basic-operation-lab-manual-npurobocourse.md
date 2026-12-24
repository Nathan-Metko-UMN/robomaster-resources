# TianbotMini Unmanned Vehicle Basic Operation Lab Manual (npurobocourse course handout)

<!-- source: https://github.com/cavayangtao/npurobocourse -->
<!-- section: learning/robotics-courses -->
<!-- about: Short beginner lab handout on driving a TianbotMini ROS car and viewing its lidar and odometry data in rviz. -->

A 6-page lab handout for an integrated design course on intelligent unmanned systems, from the cavayangtao/npurobocourse repository. It covers first use of the TianbotMini, a small ROS teaching car with lidar. It is not a RoboMaster robot, and no season is stated.

[Chinese PDF](https://raw.githubusercontent.com/cavayangtao/npurobocourse/main/%E8%AF%BE%E7%A8%8B%E6%A0%B7%E4%BE%8B/3.2_%E6%97%A0%E4%BA%BA%E8%BD%A6%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C%E5%AE%9E%E9%AA%8C%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/cavayangtao/npurobocourse) · 6 pages

## Key points

- The car carries no onboard computer. Odometry and lidar data go by wireless link to a laptop that runs ROS, so students work on high-level software and skip the low-level details.
- Setup: the two short antennas go on the car, the long one on the receiver, and the receiver plugs into the laptop, preferably on USB 3.0. Hold the power button 3 s to switch on or off; the buzzer confirms.
- Lidar light: steady red and blue means paired; blinking red means no lidar connection, so check the wiring and receiver. A blinking battery light at one bar means charge at once, because the car will not work reliably.
- Quick test without ROS: join the car's own Wi-Fi network (TianbotMini plus serial number) and open 192.168.1.1 in a phone or computer browser to drive it.
- ROS 1 workflow: start bringup.launch, confirm the connection with rostopic list, then run teleop.launch for keyboard driving. rqt_graph shows the keyboard node linked to the robot through /tianbot_mini/cmd_vel.
- Motion commands are geometry_msgs/Twist messages (three linear and three angular speeds) sent with rostopic pub. The worked example sets z angular speed to 1, which turns the car in place.
- In rviz, add the scan topic and set the reference frame to laser to see lidar data. For odometry, use the frame tianbot_mini/odom; arrows then show the robot's heading as it drives.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Hardware overview, buttons, indicator lights |
| 2 | Browser remote control and launch files |
| 3-4 | Topic graph, cmd_vel and speed commands |
| 4-5 | Lidar driver and rviz scan display |
| 5-6 | Odometry display and reference frame |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
