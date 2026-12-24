# Cost Management and Cost Control in RoboMaster (RM2020 official livestream, session 12)

<!-- source: https://bbs.robomaster.com/wiki/697214/7058 -->
<!-- section: mechanical/manufacturing -->
<!-- about: Official RM2020 livestream slides on controlling robot cost, with CNC design limits, priced part redesigns and a feeder wheel simulation. -->

Slides from session 12 of the official RM2020 online preparation streams, dated February 2020. A short part covers team budgeting and review processes; most of it is about designing cheaper machined and sheet metal parts. Prices are from 2020, but the design advice does not depend on that season's rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202002/24/173544wtjw3hithc0hm3mt.attach/RM2020%20%E7%9B%B4%E6%92%AD%E9%97%B4%E7%AC%AC%E5%8D%81%E4%BA%8C%E6%9C%9F%20%E6%88%90%E6%9C%AC%E7%AE%A1%E7%90%86%E4%B8%8E%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7058) · 55 pages · RoboMaster official livestream · 2020

## Key points

- The speaker cites an RM2019 cost survey in which most budgets ran far over plan. Separately, the slides list typical team weaknesses: no handover of past mistakes, few suppliers, small custom orders with no bargaining power, and weak part cost estimates.
- The slides claim over 85% of cost is fixed by design and about 15% by the manufacturing process. They advise controlling cost when the scheme is chosen and reviewed, not only by hunting for cheaper suppliers.
- Suggested purchasing setup: software with admin and ordinary accounts that tracks each request, stock and invoices, plus a named finance role. China University of Mining and Technology's cloud inventory system is the example.
- Swapping CNC parts for laser-cut, bent sheet metal cut two examples from 50 to 20 yuan and from 78 to 25 yuan. Merging a 5-part assembly into one sheet metal part plus two small fiberglass plates cut it from 504 to 90 yuan.
- Splitting can also save money: two complex mirrored parts quoted at 560 yuan became six simple parts at 240 yuan. Merging two mirrored camera brackets into one part saved less, 160 to 130 yuan.
- CNC pockets: make corner radii at least 1/3 of pocket depth, all equal, and slightly larger than the tool radius. Example: 12 mm deep, 5 mm radius, 8 mm tool. Depth of 2 to 3 tool diameters cuts best; 4 is the stated maximum.
- CNC limits: metal walls at least 0.8 mm, non-metal 1.5 mm; hole depth up to 4 diameters; thread depth up to 3 diameters; feature height-to-width up to 4. Leave general dimensions at about +/-0.2 mm and tighten only where needed.
- Material and setup: aluminum 6061 machines easily, while steel takes at least twice as long. POM is the easiest plastic; PEEK and nylon are hard. Aim for one clamping. Stock must be at least 3 mm larger than the part, so size parts to just fit a standard stock size.
- Standardize hole spacing on multiples of 8 or 16 mm to fit common profiles. Share motor mounts, feeder wheels, ammo feed interfaces and 17 mm shooters between robots.
- An Adams virtual prototype of a feeder showed projectiles dropping into the slots less often when speed rose from 2 to 3 r/s, so more motor speed alone does not raise fire rate. Peak torque was 2.5 N*m, within the 2310 gearmotor's 3.8 N*m.
- The revised 8-slot feeder reached a simulated 32 rounds per second at 4 r/s. It fixed the slot-filling problem, but the slides admit that jams remained.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | What counts as cost; team strengths and weaknesses |
| 6-8 | Purchasing, scheme review and development stages |
| 9-12 | Cost control overview, interference checks, finite element analysis |
| 13-16 | Adams virtual prototyping, mecanum chassis suspension example |
| 17-21 | Feeder wheel simulation and fire rate |
| 22-24 | Linkage exercise: hand calculation against simulation |
| 25-27 | Design for manufacture and cost: checklist, fewer parts |
| 28-33 | Before and after part examples with prices |
| 34-41 | Modules, assembly direction, locating features, constraints, tolerances |
| 42-46 | CNC cost: corner radii, pocket depth, walls, threads, holes |
| 47-51 | CNC cost: tolerances, clamping, material, stock size |
| 52-54 | Recommended books |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
