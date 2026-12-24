# Program structure of a RoboMaster EP infantry robot using the plaintext SDK (Python, 2024)

<!-- source: https://bbs.robomaster.com/article/9628 -->
<!-- section: s1-ep/projects -->
<!-- about: Python walkthrough and full code for driving a RoboMaster EP infantry robot over the plaintext SDK, with chassis follow, key-bound skills and a power rune solver. -->

A code walkthrough, dated March 2024, for driving a DJI RoboMaster EP as a match infantry robot from an external computer through the plaintext SDK. The team is not named. It explains each block, then lists the full Python program. It is for the EP kit, not a custom-built RMUC robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202403/23/234649j3o9ujz8qgx3qy5x.attach/%E6%AD%A5%E5%85%B5sdk%E7%9A%84%E7%A8%8B%E5%BA%8F%E5%9F%BA%E6%9C%AC%E6%9E%B6%E6%9E%84.pdf) · [Forum post](https://bbs.robomaster.com/article/9628) · 20 pages · 2024

## Key points

- Link choice: the author gives control rates of 40 Hz over USB, 20 Hz over Wi-Fi and 10 Hz over UART. USB is chosen because making the chassis follow the gimbal needs frequent updates.
- Connection: over USB the robot is at 192.168.42.2 (192.168.2.1 in direct Wi-Fi mode). Commands go over TCP port 40923 and pushed data arrives over UDP port 40924.
- A single send-and-receive function guarded by a mutex handles every command, so two threads cannot write to the robot at once. The receive call sits in a try block because it sometimes fails without a clear cause.
- Startup enters SDK mode, quits and enters again. The author does this to work around a bug that freezes the video link.
- The robot is set to free mode because any chassis or gimbal command forces it out of the built-in follow modes anyway. Chassis-follows-gimbal is therefore written by hand.
- Thread 1 reads keys, mouse, gimbal attitude and vision markers, then drives the robot. Mouse values above 125 have 255 subtracted to make them signed, and each is averaged with the previous frame to stop jerky gimbal motion.
- Chassis follow uses a PID on gimbal yaw: P = 1.6 at rest, P = 1.5 and I = 5 when moving. The integral limit is set to 0, so the I term does nothing as written. WASD directions are rotated into the chassis frame; after a sharp view change the chassis pauses briefly instead of driving the wrong way.
- Thread 2 runs longer skills picked by a shared number: Tab turns the gimbal 180 degrees (450 deg/s for 0.4 s), F fires every 0.3 s, and a third key starts the power rune routine. That key's comment says E, but code 71 is G.
- The power rune routine needs at least 5 visible markers. The fifth in the sorted list selects the operator; the code then tries orders of the other four digits until an expression equals 24, converts marker positions to gimbal angles, and fires at each marker in turn.
- Holding a mouse button adds PID aiming at the marker numbered 27, using the EP's own marker recognition. The code subtracts 10 from the first four marker IDs, so check which marker 27 means. A Kalman filter for the mouse is included but commented out.
- The author says the skill code was rushed. Suggested fixes: put skills in functions, check for operator cancel during long skills, and use more error handling. The UI thread is only an empty stub.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Pointer to the official plaintext SDK documentation |
| 4 | Connection types, control rates and socket setup |
| 5 | Send-and-receive function, mutex and startup commands |
| 6-7 | Key and mouse data class, mouse smoothing, gimbal control |
| 8 | Gimbal angle class and PID class |
| 9-10 | Chassis-follows-gimbal function and direction mapping |
| 10-11 | Skill thread, key bindings and suggested improvements |
| 11-19 | Full program listing |
| 12-13 | Power rune solver and firing code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
