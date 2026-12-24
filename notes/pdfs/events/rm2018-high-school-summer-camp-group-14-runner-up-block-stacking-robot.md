# RM2018 High School Summer Camp, Group 14 (Runner-up): Block-Stacking Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/5549 -->
<!-- section: events/rmyc -->
<!-- about: Runner-up report from the 2018 high school camp: a block-stacking robot with a four-bar lift, gripper control comparison, storage conveyor and grid path solver. -->

Technical report by Group 14, runner-up at the 2018 RoboMaster high school summer camp. It covers a remote-controlled robot that grabs, stores and places colored blocks, plus a path-filling solver. The camp game was its own task, so it does not match RMUC or RMUL rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/123504susu0b93u5g359l3.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-14.pdf) · [Forum post](https://bbs.robomaster.com/article/5549) · 35 pages · Group 14, RM2018 High School Summer Camp · 2018

## Key points

- Robot layout: 480 x 500 mm mecanum chassis sized to pass between blocks, with a body made from three plates to save weight and lower the center of mass. The storage bay has a 550 mm axle distance.
- Motors: four 3508 on the chassis, two 2006 on the lift arm, one 2006 on the gripper and one 3508 on the storage conveyor.
- The lift arm is a parallel four-bar linkage designed to avoid dead points. Rubber bands offset gravity, and closed-loop PID holds the arm where the operator stops it.
- Gripper control: they compared open-loop stall, PID with a low-pass filtered target, and PID with a target set past the closed position. For hard blocks the results were nearly the same, so they chose open-loop stall as the simplest.
- The PID variants grip by leaving a deliberate error: if the jaws close at 1000 degrees, asking for about 100 more keeps torque on the block. The team says this suits soft objects well.
- The storage conveyor indexes shelves by encoder angle, and a laser sensor blocked by a block marks that shelf as full.
- Admitted problem: high friction in the conveyor made it settle early and take about 5 s to correct. They raised the integral term to force overshoot, and redesigned the storage bay with slide rails to keep the shelves level.
- The solver fills an 8 x 8 grid with paths joining four points in each of four colors. Brute-force search took from 94 ms to 23 s and exceeded the 60 s limit in 5 of 14 tests.
- The version used (2.1) runs dynamic programming along the filled/unfilled boundary, then rejects loops with union-find. It took about 3.7 to 4.2 s in 13 of 14 tests, with one outlier at 18.1 s.
- The solver needed about 1 GB of memory, but phones usually cap an Android app's heap at 512 MB. They moved the computation to a PC server that the Kotlin app calls over HTTP.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Requirements, actuator and sensor list, techniques used |
| 3-4 | Overall workflow and mechanical layout |
| 5-6 | Embedded control: lift arm, chassis, gripper, conveyor |
| 6-7 | Solver versions and flowchart |
| 8-9 | Vision alignment and phone app interface |
| 9-14 | Mechanical analysis: body, linkage, rubber band balance |
| 15-17 | Solver test data and run times |
| 18 | Memory problem, conveyor fix, self-assessment |
| 20-32 | Appendix: firmware link and C++ solver source |
| 32-34 | HTML debug page, vision and app code references |
| 34-35 | Member reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
