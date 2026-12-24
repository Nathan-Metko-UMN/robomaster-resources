# Choosing an H-bridge for brushed DC motors: BJT vs MOSFET vs L298 (2015)

<!-- source: https://bbs.robomaster.com/article/1005 -->
<!-- section: electrical/motor-drivers -->
<!-- about: Compares bipolar, MOSFET and L298 H-bridges for small brushed motors at 2 A, with voltage drop, power loss and efficiency figures. -->

Short tutorial from 2015 by the maker of a small hobby car kit, shared on a forum; no team is named. It compares three ways to build an H-bridge for small brushed motors at 2 A and 5-12 V. It covers hobby-scale parts, not RoboMaster brushless motors and ESCs, and the parts are dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201509/24/143214u3pao3sp5jupzbul.attach/%E5%85%B3%E4%BA%8E%E7%9B%B4%E6%B5%81%E7%94%B5%E6%9C%BA%20H%20%E6%A1%A5%E9%A9%B1%E5%8A%A8%E6%96%B9%E6%A1%88%E7%9A%84%E9%80%89%E6%8B%A9.pdf) · [Forum post](https://bbs.robomaster.com/article/1005) · 11 pages

## Key points

- Main argument: voltage and current ratings can be met by picking suitable parts, and avoiding shoot-through is the control side's job. The voltage drop across the conducting arms is what really separates the options.
- Loss in the bridge at 2 A: about 2 W for the D772/D882 bipolar pair, 0.76 W for the 2301/2302 MOSFET pair (worst-case resistance), and 9.8 W for the L298.
- Efficiency driving a 4.5 V, 2 A motor: 92% with MOSFETs (4.88 V supply needed), 81% with bipolar transistors (5.5 V), 48% with the L298 (9.4 V).
- MOSFET drop is current times on-resistance. At 4.5 V gate drive and 2 A, the 2301 (0.093 ohm typical, 0.13 max) drops 0.19-0.26 V and the 2302 (0.045 typical, 0.06 max) drops 0.09-0.12 V.
- The L298 loses up to 4.9 V in total at 2 A, so a motor that needs about 2 A to start will not run from 5 V. The author cites a student whose motor only twitched on a 5 V supply.
- The L298 motor supply must also sit at least 2.5 V above the logic high level. With 5 V logic, that means 7.5 V or more on the motor side.
- Bridge drop decides motor choice: on 4 rechargeable cells (4.8-5 V), the author's car needed 3 V motors with the bipolar bridge, then moved to 4.5 V N20 motors after switching to MOSFETs.
- Braking means closing both switches on the same rail, which shorts the motor's back-EMF. Coasting means opening all four, so the motor spins down slowly.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Scope and how an H-bridge works: forward, reverse, brake, coast |
| 3-5 | Bipolar and MOSFET bridge circuits |
| 5-6 | Selection criteria and the three options compared |
| 7-8 | Voltage drop figures for each part |
| 8-9 | Power loss, efficiency and motor choice |
| 9-10 | L298 supply voltage limits |
| 11 | List of datasheets used |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
