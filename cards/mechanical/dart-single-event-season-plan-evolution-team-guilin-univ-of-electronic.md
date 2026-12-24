# Dart Single-Event Season Plan, Evolution team, Guilin Univ. of Electronic Technology, 2022

<!-- source: https://bbs.robomaster.com/article/8751 -->
<!-- section: mechanical/dart -->
<!-- about: 2022 season plan for a friction-wheel dart launcher with mechanical and camera-guided darts, including rules analysis, schedule and a 25,224 yuan budget. -->

Season plan (Dec 2021) by team Evolution for the 2022 dart target-shooting single event: rules, launcher and dart concepts, schedule and budget. It is a plan with no test results. It relies on 2022 rules, such as no dart launch speed limit, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/17/152112oio494oha8uglhj0.attach/2022robomster%20%E9%A3%9E%E9%95%96%E6%89%93%E9%9D%B6%E5%8D%95%E9%A1%B9%E8%B5%9B%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8751) · 17 pages · Evolution, Guilin University of Electronic Technology · 2022

## Key points

- Goals: hit the outpost with at least 50% of darts, hit the base at least once, load and fire quickly, and qualify for the single-event finals.
- 2022 event format as the team reads it: two attempts of 1 minute each, with 3 minutes of setup before the first and 2 before the second. The better damage total counts; ties go to more time left, then to lighter darts. At least one outpost hit is needed for an award.
- The launcher moves from last season's rubber bands to friction wheels because the 2022 rules dropped the launch speed limit. Expected gains are steadier speed and direction, and quick speed changes between outpost and base. It has one channel, trading several ready darts for consistency.
- Friction wheels use M3508 motors with proportional-only speed control. The key requirement is that wheel speed recovers quickly after each shot so the next dart leaves at the same speed.
- Yaw and pitch use stepper motors, kept from the previous season. Tuned step counts are saved to flash so an automatic routine can return to the stored angles.
- Two darts are planned: a purely mechanical one, and a guided one where a Raspberry Pi finds the guide light and a tail propeller corrects the path. The team warns that switching the propeller on at the wrong time could make it worse than the mechanical dart.
- Spiral tail fins spin the dart for stability. More twist or fin area gives more spin but more drag and less range; multi-stage friction wheels are suggested to recover range.
- Tail fins tend to break on landing, but reinforcing them moves the center of mass and makes test results hard to compare. The advice is to hold the center of mass nearly constant between revisions.
- Range is first estimated with drag-free projectile equations and then adjusted, with a launch angle below 45 degrees to allow for drag.
- Electronics reuse the team's common boards: a chassis power distribution board and a four-layer STM32F427 main controller. An MCP2517FD chip adds CAN FD over SPI because the F427 lacks it.
- Schedule: mechanical dart body by 15 Oct 2021, launcher assembled by 25 Nov, launcher tuning by 5 Dec, guided dart body by 10 Jan 2022, and guided dart tuning by 1 Feb 2022.
- Budget is 25,224 yuan: 17,520 for embedded control parts (including 12 M3508 motors and 12 C620 ESCs), 7,500 mechanical and 204 vision. Funding targets are 10,000 yuan from the school and 20,000 from sponsors.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Team culture and shared goals |
| 5-6 | Skill goals for each group |
| 6-7 | Event rules, ranking and needs analysis |
| 8-9 | Launcher and dart mechanics, drag, tail fins |
| 9-10 | Embedded control: friction wheels, steppers, guided dart |
| 11 | Vision guidance plan |
| 11-12 | Power distribution and main controller boards |
| 12 | Schedule |
| 12-14 | Staffing and roles |
| 14-15 | Budget table |
| 15-16 | Funding and sponsorship timeline |
| 16 | References on projectile motion |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
