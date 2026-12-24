# DJI RoboMaster M2006 P36 brushless gearmotor user manual, v1.0 (March 2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809956 -->
<!-- section: parts/motors -->
<!-- about: Official DJI manual for the M2006 P36 gearmotor: mounting dimensions, C610 wiring, load curves, rated performance and motor constants. -->

DJI's official 10-page manual for the M2006 P36, a small 36:1 brushless gearmotor with a built-in position sensor, normally paired with the C610 ESC. It covers mounting dimensions, wiring, load curves and motor constants. Version 1.0, dated March 2019.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/9d603c401183455eb7891344d83c2a101760806490524/RM%20M2006%20P36%E7%9B%B4%E6%B5%81%E6%97%A0%E5%88%B7%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809956) · 10 pages · DJI RoboMaster (manufacturer)

## Key points

- With the C610 ESC at 24 V: no-load speed 500 rpm at 0.6 A, rated speed 416 rpm, maximum continuous torque 1 N·m at 3 A, peak efficiency 66%.
- With DJI's Z650 ESC at 24 V: no-load speed 777 rpm at 0.8 A, rated 555 rpm and 0.8 N·m at 3.7 A, peak efficiency 66%. Stall is listed as 7 N·m at 27.3 A; no stall figures are given for the C610.
- Currents are measured at the ESC input, and efficiency is for motor plus ESC together. Do not read the rated amps as phase current.
- Constants for modeling: torque constant 0.18 N·m/A, speed constant 32.96 rpm/V, speed-torque gradient 110 rpm/N·m, mechanical time constant 52.78 ms, 7 pole pairs.
- Electrical and physical values: phase resistance 461 mΩ, phase inductance 64.22 μH, weight 90 g, maximum dynamic radial load 495 N, ambient range 0-55 °C.
- Mounting holes: the output end has M3 threads 5.5 mm deep, and the rotor end has three M2 threads 3 mm deep. Choose screw lengths to suit these shallow holes.
- Wiring to the C610 takes two connections: the 4-pin position sensor cable and the three-phase power leads. The phase connector is keyed, so check that it mates correctly.
- The curves were taken at 24 V, 25 °C room temperature and normal cooling, and are for reference only. DJI says to set run time by actual temperature and cooling, and to avoid stalling because it can burn out the motor.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Safety notes and product introduction |
| 4 | Cable identification and mounting dimensions |
| 5 | Output and rotor end hole drawings; C610 wiring diagram |
| 6 | C610 wiring steps; load curves in closed-loop and open-loop speed control |
| 7 | Z650 load curve and continuous operating range chart |
| 8 | Rated performance with C610 and with Z650 |
| 9 | Motor constants, weight, radial load and temperature range |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
