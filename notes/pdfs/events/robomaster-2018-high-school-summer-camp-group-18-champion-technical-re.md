# RoboMaster 2018 High School Summer Camp: Group 18 (champion) technical report

<!-- source: https://bbs.robomaster.com/article/5548 -->
<!-- section: events/rmyc -->
<!-- about: Winning 2018 high school camp report on a block-stacking robot: friction wheel intake, cable lift, storage tray, OpenCV alignment, and full code. -->

Technical report by the six-person winning group of the 2018 RoboMaster high school summer camp. Their robot picks up, stores and stacks toy-brick blocks to build or tear down "castles". This was a one-off camp task, not an RMUC or RMUL match, so only the mechanisms and code ideas carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/111725ei13a034ps66mni4.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-18.pdf) · [Forum post](https://bbs.robomaster.com/article/5548) · 42 pages · Group 18, RoboMaster 2018 High School Summer Camp · 2018

## Key points

- Intake: a single swing arm with two silicone friction wheels (35 Shore hardness, about 40 mm total squeeze). They chose wheels over a claw for grip and tolerance to misalignment. Two small air cylinders (10 mm bore, 25 mm stroke) clamp the lower blocks while the wheels pull the top one off a stack.
- Blocks are taken from the short side, because the supply area is tightly packed and the robot then never has to drive into it. The chassis is 500 x 450 mm to pass through gaps of about 680 mm between castles.
- Storage: a belt-driven sliding tray with two columns and a flip-out plate. It held up to 12 blocks in tests, but 4 was the best load: one-at-a-time handling won at short range, bulk storage at long range.
- Lift: double slide rails raised by a cable on a spool and lowered by gravity. 45-degree helical gears let the motor sit under the base plate, leaving room above for the pneumatics.
- The arm's 3508 motor, on a 24:35 belt stage, briefly drew close to 10 A and 250 W. Rubber bands added as a counterbalance cut the load.
- Shaft failure: M5 cup-point set screws dented the soft shaft, so pulleys slipped and were hard to remove. The fix was a hardened shaft of the same size plus an external flange with M4 set screws.
- Semi-automatic pick and place runs as a timed sequence. Infrared sensors count stored blocks and set the lift height. Motors use position loops around speed loops, with different PID gains per arm phase because gravity load changes with angle.
- Vision on a DJI Manifold uses OpenCV: HSV threshold, open/close filtering, then a minimum-area rotated rectangle. It sends the horizontal pixel offset over UART at 9600 baud, 10 times a second. It was accurate only close to the block, so alignment runs only while a key is held.
- Check the code before reuse: the UART callback on page 18 uses = instead of == when testing the sign character, so as printed every offset is treated as negative.
- The stage 1 puzzle (joining same-colored castles on an 8 x 8 grid) is solved by depth-first search. Five test maps took 0.012 to 3.168 s, 0.703 s on average, against 2 minutes of setup time.
- Lessons they admit: poor time management and late faults left no time for driver practice or tuning the automation. They advise finishing and refining the CAD model before building anything from spare parts.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Task analysis and strategy |
| 4 | Overall plan |
| 5-8 | Intake, lift and storage mechanisms |
| 8-11 | Embedded control, electrical parts list, pick and place sequences, UART format |
| 11-12 | Path search algorithm and operator UI |
| 13-14 | Block recognition with OpenCV |
| 15 | Sizing, motor load and shaft failure fix; arm beam stress analysis |
| 16-17 | Algorithm timing tests |
| 17-18 | Testing, results and lessons |
| 18-25 | Embedded C code |
| 25-27 | Path search C++ code |
| 27-33 | Vision C++ code |
| 33-37 | UI C# code |
| 38-42 | Mechanical drawings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
