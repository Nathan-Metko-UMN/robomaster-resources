# Jilin University TARS_Go: 2023 hero robot mechanical design notes

<!-- source: https://bbs.robomaster.com/article/9447 -->
<!-- section: mechanical/hero -->
<!-- about: Design notes for Jilin University's 2023 hero robot: side ammo feed, third friction wheel, gravity compensation, chassis, and the faults they fixed. -->

Mechanical write-up of the 2023 season hero robot (42 mm) by TARS_Go of Jilin University, released with their open-source design. It covers gimbal, side ammo feed, shooter, chassis and suspension, plus the faults found in testing and matches. Check its figures against the current rules before reuse.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/14/162116jlwz13faxa09o96o.attach/RM2023-%E5%90%89%E6%9E%97%E5%A4%A7%E5%AD%A6-TARS_Go%E6%88%98%E9%98%9F-%E6%9C%BA%E6%A2%B0%E8%AE%BE%E8%AE%A1%E5%BC%80%E6%BA%90-%E8%8B%B1%E9%9B%84%E6%9C%BA%E5%99%A8%E4%BA%BAdocx.pdf) · [Forum post](https://bbs.robomaster.com/article/9447) · 22 pages · TARS_Go, Jilin University · 2023

## Key points

- Core figures: 30 kg, 766 x 655 x 612 mm, center of mass at 217 mm, 80-round magazine, about 60 rounds per minute, 30 degree climb. Gimbal pitch limits are listed as 22 and 48 degrees.
- Reported shooting: muzzle speed tops out at a steady 15.2 m/s with 0.4 m/s variation. Hit rate on a small armor plate was 95% at 5 m, 75% at 10 m and 25% at 20 m.
- Side ammo feed replaced a gooseneck feed, whose path length changes with pitch and can upset muzzle speed. It weighs more but keeps the path smooth; the idea came from South China University of Technology's open-source hero.
- A small third friction wheel holds back each round: 25 mm, rubber-coated to Shore A45, driven by an N20 gearmotor. It replaced a spring stop after jams in matches the season before. A microswitch confirms that a round is ready.
- The first N20 motor ran at only 75 rpm and made firing slow. A thinner motor mount allowed a 10 mm shaft version at 200 rpm, which cut the delay without letting rounds slip out.
- Microswitch details: a separate nylon printed mount instead of a one-piece barrel part saved nearly 300 yuan. The hole center ended up 3.5 mm from the barrel's top surface, because rounds missed the switch in earlier positions.
- Friction wheels use M3508 rotors at 38.5 mm spacing on two 6 mm fiberglass plates. Muzzle speed dropped after transport in a flight case; tight-fit bolts did not cure it, so they loosened and retightened the motor bolts after each move.
- Pitch balance combines the onboard computer as a counterweight with a spring gravity compensator based on Guangdong University of Technology's design. Gimbal cables upset the balance, which spring preload partly corrected.
- The yaw axis uses a 1:1 timing belt; the best center distance was the theoretical value plus 0.6 mm. Large cutouts in the motor plate let it bend and tilt the pulley, so they were removed.
- The aluminum square tube frame broke at a wheel module joint after a collision in the University League. The team then reinforced all eight such spots with fiberglass plate.
- Feeder wheel jams came from a two-bearing finger whose outer bearing pushed rounds toward the guide strip at the exit. Shortening the finger fixed it. The final feeder has seven fingers and bearings along the ammo path.
- Admitted failures: unstable muzzle speed early on, two jams in matches from projectile size, and a ramp jump never tested because the practice ramp came too late and the robot was not yet stable. They blame unclear schedules and too little testing off the field.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Role, sensors, motors and performance figures |
| 6 | Gimbal structure and side ammo feed |
| 7 | Shooter, third friction wheel and microswitch |
| 8 | Gravity compensation |
| 9-10 | Sensor mounting and cable routing |
| 10-11 | Friction wheel motor plate, stress analysis, speed loss after transport |
| 11 | Yaw axis, slip ring and belt |
| 12 | Frame and the collision repair |
| 13-14 | Feeder wheel and wheel modules |
| 14-15 | Shock absorber geometry and adaptive suspension |
| 16-17 | Protective shell, LED and buzzer signals for the operator |
| 18-19 | Fixes for firing delay and feeder jams |
| 20-21 | Lessons learned and reference designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
