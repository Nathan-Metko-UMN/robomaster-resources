# RM2015 Summer Camp Report No. 7: Embedded Control Board for a Drone Ball Gripper

<!-- source: https://bbs.robomaster.com/article/1956 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Custom STM32 board and simple firmware for a drone's ball-grabbing arm at the RM2015 summer camp, with serial commands resent until confirmed. -->

Short 6-page write-up by a RoboMaster 2015 summer camp group (team not named), posted January 2016. It covers the custom STM32 board and firmware that drive a ball-grabbing arm on a drone. The camp task is old and is not a current RoboMaster match task.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/152814luylrzd9brugld3u.attach/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6-7.pdf) · [Forum post](https://bbs.robomaster.com/article/1956) · 6 pages · 2015

## Key points

- The group designed its own control board instead of carrying a ready-made STM32 module, to cut the load on the drone. It has PWM outputs plus buttons and LEDs for debugging, and they report stable operation with no faults.
- Work split: a mini PC on the drone recognizes the target area and sends a grab or release command over serial. The board only runs the servo-driven arm.
- Grab: the arm opens over the loading area, the drone's own downward settling traps some balls, then the servo closes the arm around them. The group says it was the only one to grab 5 green balls.
- Release: over the drop area the servo opens and closes the arm repeatedly for about 5 s to shake the balls loose. The code does this with servo commands of 60 and 0 separated by 500 ms delays.
- Serial link: UART3 at 115200 baud. An interrupt stores bytes in a ring buffer, which is then parsed with frame header and tail checks. Command byte 0x55 means grab and 0x11 means release.
- Reliability: the board reports back when an action is finished, and the PC keeps resending the command until it gets that reply.
- The main() listing is a simple polling loop with blocking delays, so the board cannot parse a new command during the release sequence. The helper functions and the parser code are not included.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Board purpose, schematic and PCB layout |
| 2-3 | Board photo, grab and release sequence, result |
| 3-6 | main() code listing |
| 6 | Serial protocol, command bytes and resend logic |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
