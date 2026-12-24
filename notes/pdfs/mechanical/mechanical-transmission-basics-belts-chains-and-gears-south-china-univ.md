# Mechanical transmission basics: belts, chains and gears (South China University of Technology)

<!-- source: https://bbs.robomaster.com/wiki/697214/5848 -->
<!-- section: mechanical/design-skills -->
<!-- about: Beginner comparison of timing belt, chain and gear drives for RoboMaster robots, with tradeoffs and photos of 2017 hero robots. -->

Illustrated beginner article on belt, chain and gear drives, written by South China University of Technology's team for RoboMaster's official channel. File dated April 2019, but the text seems to be from 2018 and its photos show 2017 hero robots. The hero size limit it cites is from that era.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/22/144641zdsq9e82jybezyhl.attach/%E6%8B%B3%E5%A4%B4%E5%A4%A7%E7%9A%84%E7%94%B5%E6%9C%BA%E8%83%BD%E6%8B%89%E5%8A%A8%E5%8D%A1%E8%BD%A6%EF%BC%9F%E4%BD%A0%E5%AF%B9%E6%9C%BA%E6%A2%B0%E4%BC%A0%E5%8A%A8%E7%9A%84%E5%8A%9B%E9%87%8F%E4%B8%80%E6%97%A0%E6%89%80%E7%9F%A5%EF%BC%81.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/5848) · 26 pages · South China Tiger (Huananhu), South China University of Technology

## Key points

- Why not direct drive: size limits leave little room for motors. At the time a hero had to fit an 800 x 800 x 800 mm box at inspection, so some teams moved the gimbal motor to the side and linked it by a transmission.
- A reduction stage trades speed for torque, so a small motor can move a heavy mechanism. One motor can also drive several outputs: Northeastern University's 2017 hero ran four claws from one motor.
- Belts are light, cheap, tolerant of misalignment and absorb some shock. Friction belts slip under overload, which protects parts but makes the ratio unsteady, so teams prefer toothed timing belts for angle and speed control.
- Timing belt pulleys wear little and can be aluminum alloy, which keeps the drive light. Belts need preload, often from an idler used as a tensioner, and can snap under too much load. For high torque, use a wider belt or a chain.
- Chains are compact, tough, cheap and carry more torque than belts. The costs are weight (chain and sprockets must be steel), wear, noise, and lower efficiency and control precision.
- Silent (inverted-tooth) chain runs smoother and quieter and takes repeated shock such as hard braking, but costs more. Guide plates running in a groove cut in the sprocket stop the chain from walking sideways.
- Gears suit short distances and give a steady ratio, with efficiency up to 99%. Planetary sets give a large reduction in little space. Bevel or worm gears turn the shaft direction so a motor can stand upright, but worm gears are inefficient. The title example is a geared M3508 motor that can pull a truck.
- Gears need accurate machining and mounting. With poor tooth surfaces, efficiency can fall well below that of a timing belt or chain, so count installation and maintenance in the cost.
- Gears in critical positions need a hard surface and a tough core, reached by carburizing, nitriding or surface quenching, often on alloy steel. Cheap, light nylon gears are fine only where there is little shock.

## Where to look

| Pages | Topic |
|---|---|
| 2-6 | Why robots use transmissions, with 2017 hero examples |
| 6-11 | Belt drives: friction and timing belts, tensioning, belt construction |
| 11-16 | Chain drives: parts, tradeoffs, silent chain and guide plates |
| 16-18 | Gear drives: planetary, bevel and worm gears |
| 18-22 | Gear tooth shape, machining, materials and heat treatment |
| 22-23 | Gear cost, nylon gears and how to choose a drive |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
