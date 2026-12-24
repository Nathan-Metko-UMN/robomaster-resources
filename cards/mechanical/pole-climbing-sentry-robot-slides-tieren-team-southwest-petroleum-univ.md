# Pole-climbing sentry robot slides, Tieren team, Southwest Petroleum University (RM2015)

<!-- source: https://bbs.robomaster.com/article/1259 -->
<!-- section: mechanical/sentry -->
<!-- about: Short RM2015 slide deck on a sentry that drives to a pole, clamps it with a scissor jack, climbs and sends back video. -->

Slides (21 pages) on the sentry of the Tieren (Iron Man) team, Southwest Petroleum University, from the RM2015 finals reports. The cover cites a special award for best sentry. The robot drives to a pole, clamps it, climbs and sends back video. The deck is old, and later seasons changed the sentry's role.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/04/171454gvypy0343bjym7y7.attach/%E5%93%A8%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA-%E9%93%81%E4%BA%BA%E6%88%98%E9%98%9F_%E8%A5%BF%E5%8D%97%E7%9F%B3%E6%B2%B9%E5%A4%A7%E5%AD%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/1259) · 21 pages · Tieren (Iron Man) team, Southwest Petroleum University · 2015

## Key points

- The motion is split into four stages: drive horizontally, clamp the pole, climb, and point the camera. One start button runs the sequence.
- Limit switches trigger the stage changes: reaching the pole starts the clamping, and a second switch confirms the clamp and starts the climb. An ultrasonic sensor measures climb height.
- The clamp is built around a scissor jack carried on a small wheeled cart. Powered wheels handle driving and climbing, and passive wheels support the horizontal motion.
- The main controller is a Freescale MC9S12XS128 on a soldered circuit based on its minimum-system schematic, programmed in CodeWarrior IDE v5.9. This is a dated platform, so the code approach has little reuse value today.
- Firmware covers motor control, gyro rotation angle, limit switch reading, ultrasonic height, digital servos and a Nokia 5110 LCD.
- A wireless serial module carries remote commands and sends debug values to a simple PC program. Video comes from an AV camera over a wireless video link.
- The team says many attempts failed before this design and claims fast climbing and accurate positioning, but the slides' text gives no speeds, heights, masses or test data.

## Where to look

| Pages | Topic |
|---|---|
| 4 | System overview and run flowchart |
| 5 | Mechanical views, front and right side |
| 6-7 | Motion sequence, wireless control and PC program |
| 9-10 | Hardware choices, controller and development tools |
| 12-13 | Circuit build and mechanical assembly |
| 14-15 | Firmware functions |
| 16-18 | Start-up, approach, clamp, climb and camera tests |
| 19 | Summary |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
