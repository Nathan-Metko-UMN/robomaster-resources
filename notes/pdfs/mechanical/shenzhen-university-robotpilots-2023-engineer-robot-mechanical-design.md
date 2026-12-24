# Shenzhen University RobotPilots: 2023 engineer robot mechanical design notes

<!-- source: https://bbs.robomaster.com/article/9420 -->
<!-- section: mechanical/engineer -->
<!-- about: Design notes for RobotPilots' 2023 engineer robot: 3 linear and 4 rotary axes, differential wrist, suction gripper, and fixes made between the regional and national finals. -->

A 7-page write-up by the RobotPilots team of Shenzhen University on the mechanical design of its RM2023 engineer robot, comparing the regional and national finals versions. It is built around the 2023 ore and economy rules, so check task priorities and size limits against the current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/07/143325iuzz6lr1i6mz2p76.attach/%E6%B7%B1%E5%9C%B3%E5%A4%A7%E5%AD%A6RobotPilots%E6%88%98%E9%98%9F2023%E8%B5%9B%E5%AD%A3%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9420) · 7 pages · RobotPilots, Shenzhen University · 2023

## Key points

- Layout: three linear axes plus four rotary axes (yaw, large roll, pitch, small roll) instead of a six-axis arm. The team judged that this uses the cubic size limit better, is easier to control and is a safer baseline.
- One ore gripper only, for reliability and simple operation. Task priority was regular slot ore, high-difficulty exchange, mid-air catch, ground ore, then ore in uncertain poses; moving obstacle blocks came last.
- The regional version had only yaw, pitch and roll at the end. It hit the large resource island when reaching for ores 1, 3 and 5, and could not get low enough for ground ore. A large roll axis between yaw and pitch fixed both for the finals.
- Measured: 595 x 595 x 590 mm at start, 32.85 kg, 1095 mm maximum forward reach, 980 mm mid-air catch height. Joint ranges, ignoring collisions with the robot itself: pitch -90 to 45 deg, large roll -45 to 225 deg, yaw -90 to 180 deg, small roll unlimited.
- Forward axis: fixed motor, four rails with two sliders each, and one rail per side moving with the extension for stiffness. Sideways axis: motor rides along a fixed rack. Its two rails are hard to get parallel and need adjusting at assembly.
- Lift: chain-driven double-stroke stage on MGN12R rails with two MGN12C sliders each. The 3508 motor drives the sprocket through a clamping sleeve; idler sprockets sit in POM supports with thrust and flanged bearings.
- Yaw and large roll each use a 2006 motor with one gear stage of about 3:1 and a hollow gear shaft for wiring. 6020 motors were rejected as too heavy and bulky. Thin-wall bearings were strong enough but leave slight play. The yaw axis must sit over 100 mm from the sideways stage so ore clears the robot.
- A bevel gear differential drives pitch and small roll, so two small motors share both loads. The large bevel gear is about 80 mm across, near the minimum for the chosen suction cup, with module 1.5 because printed gears are weak.
- The 3M timing belts must be very tight or they skip teeth. The team picks a stock belt length, calculates the center distance and adds 1 mm, which avoids a tensioner. Too much extra distance makes the belt impossible to fit.
- Suction: 63 mm double-bellows cup, 35 L/min brushed pump, 4 mm OD hose for fast response, and a sealing ring at every connection to the cup. The pump burned out at the national finals.
- The regional camera had pitch and yaw axes, which added error to the vision solution. The finals version lets the camera only lift, while the video link lifts and pitches for a better operator view.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task priorities and choice of layout |
| 1-2 | Regional version problems and the finals axis layout |
| 2-3 | Measured size, weight, joint ranges and function list |
| 3 | Forward and sideways linear axes |
| 4 | Lift, mecanum wheel modules, yaw and large roll axes |
| 5 | Differential wrist, belt sizing, suction and ore-flipping mechanism |
| 6 | Camera and video link gimbal |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
