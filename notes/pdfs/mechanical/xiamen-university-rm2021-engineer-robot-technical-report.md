# Xiamen University RM2021 engineer robot technical report

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: mechanical/engineer -->
<!-- about: Short report on Xiamen University's 2021 engineer robot: two-stage lift, ore claw, ore rotation for exchange, and rescue mechanism. -->

A 9-page report by Xiamen University's engineer group on its RM2021 engineer robot, covering ore grabbing, ore exchange and rescue. The program, circuit and BOM sections have headings but no readable text in our extract. It targets the 2021 rules, so check current rules before copying the layout.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TechnicalReports/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RM2021%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E5%B7%A5%E7%A8%8B.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 9 pages · Xiamen University · 2021

## Key points

- The team ranked ore grabbing and exchange as very important because the 2021 economy system tied ammo supply to earnings. Rescuing knocked-out teammates was the other main task.
- The first lift stage raises the whole upper structure with two 3508 motors and timing belts. Speed and travel are easy to control, but it is not very fast.
- Admitted mistake: two motors could not lift the upper structure smoothly. The team concludes it needs at least four, one near each corner.
- The second lift stage uses two rodless air cylinders, so the claw can reach ore both on the ground and higher up, including on the resource island.
- Two 3508 motors swing the claw arm. Two air cylinders form a self-adapting grip with some sideways freedom, so it can pick up ore that is off center.
- To get the ore's barcode facing down for exchange, motors at the claw tip spin the ore and two 2006 motors under the holding tray turn it. Together they can reach any orientation, moving in steps.
- The robot has no pitch and yaw gimbal because it has no shooter or slip ring. The video link normally faces forward, and mouse movement turns the whole robot instead.
- The video link does not rise with the lift, so a separate camera on top feeds a small Raspberry Pi screen beside it. A motor turns the video link 90 degrees right so the operator can watch the grab.
- The chassis has four mecanum wheels, with cylinder-driven rescue claws at the front and rear. Another cylinder underneath extends and retracts the rescue card.
- The upper structure separates quickly from the chassis for carrying. Most parts are fiberglass plate with large cutouts, aluminum tube and 3D prints, which saves weight and eases repair and wiring.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Task priorities, chassis and rescue mechanism |
| 3 | First lift stage and its weakness |
| 4-5 | Upper structure, claw and second lift stage |
| 6 | Ore holding and rotating tray; program design heading |
| 7 | Circuit design heading |
| 8-9 | System analysis: grabbing, operator view, exchange, rescue |
| 9 | Ergonomics, materials, cost control and BOM heading |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
