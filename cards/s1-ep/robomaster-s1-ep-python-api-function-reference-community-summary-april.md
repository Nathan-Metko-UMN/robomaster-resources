# RoboMaster S1/EP Python API function reference, community summary (April 2020)

<!-- source: https://bbs.robomaster.com/article/7271 -->
<!-- section: s1-ep/sdk -->
<!-- about: Function-by-function reference for the RoboMaster S1/EP on-robot Python API, with parameter ranges, return formats and usage notes. -->

A 40-page list of the Python functions used to program DJI's RoboMaster S1 and EP robots, shared on the forum in April 2020 with the author's own test notes. It covers the on-robot scripting API, not competition robots. It is old, so check names and ranges against DJI's current docs.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202004/28/170523ro6edtpd3rp3vopq.attach/Robomaster%20SDK.pdf) · [Forum post](https://bbs.robomaster.com/article/7271) · 40 pages · Not stated · 2020

## Key points

- Function names, enums and ranges are already in Latin text, so much of it is usable without Chinese. The Chinese parts explain behavior, units and pitfalls.
- Chassis limits: translation 0 to 3.5 m/s (default 0.5), rotation 0 to 600 deg/s (default 30), each mecanum wheel -1000 to 1000 rpm, single distance moves up to 5 m, timed moves up to 20 s.
- For repeatable driving, the notes rate move_with_time as smoother and more accurate than move plus a sleep, or than move_with_distance.
- Position readings mix two references: the x/y axes follow the barrel direction at power-on, but the origin is the chassis center when the program starts. Turning the robot 90 deg in between makes the axes look swapped.
- Gimbal limits: yaw -250 to 250 deg, pitch -20 to 35 deg. The rotate_with_degree call is relative to the current pose, while yaw_ctrl, pitch_ctrl and angle_ctrl are absolute to the chassis. In angle_ctrl, the yaw target is ignored when the gimbal follows the chassis.
- Blocking matters: fire_once and the gimbal's rotate_with_degree block, while fire_continuous and gimbal rotate return at once. gun_ctrl.stop only affects continuous fire, which defaults to one shot per second.
- The six PWM ports run at 50 Hz and idle at 7.5% duty. Hobby servos need 2.5 to 12.5% (0.5 to 2.5 ms pulses for -90 to 90 deg); LED strips can use 0 to 100%.
- Vision recognition is off until enabled per type (marker, pose, robot, person, line). Marker range can be set from 0.5 to 3 (no unit printed, presumably meters), and detect_marker_and_aim gives up after 5 s without a target.
- Line detection returns 42 values: a point count fixed at 10, a line type (none, single, Y-junction, crossroads), then x, y, tangent angle and curvature for ten points from near to far.
- Indexing trap: vision calls return normal Python lists that start at 0, but DJI's own RmList class starts at 1.
- A built-in PID object, rm_ctrl.PIDCtrl, takes set_ctrl_params(kp, ki, kd) and set_error, then get_output. A short example is on the last page.
- Watch for typos when copying code: the square root function is printed as math.sqtr (Python's is math.sqrt), one LED call is printed as set_signle_led, and the countdown sound has two different names on page 36.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | System: robot modes, timers, camera zoom, clock |
| 3-6 | LED effects |
| 7-8 | PWM ports and servo duty cycle |
| 8-13 | Chassis motion and stick overlay |
| 13-15 | Chassis attitude, position and impact detection |
| 15-19 | Gimbal control and angle readout |
| 19-20 | Shooter commands |
| 20-23 | Vision and sound setup, marker aiming |
| 23-27 | Recognition events and conditions |
| 27-31 | Detection data formats and ID tables |
| 31-34 | Armor plate hit detection |
| 34-35 | Phone or tablet attitude and acceleration |
| 35-37 | Sounds, photos and video recording |
| 37-39 | Control statements and math functions |
| 39-40 | RmList and PID examples |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
