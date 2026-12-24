# Tunnel-passing engineer robot, mechanical design notes, Taiyuan Institute of Technology, 2025

<!-- source: https://bbs.robomaster.com/article/813059 -->
<!-- section: mechanical/engineer -->
<!-- about: Design notes for a 33 kg tunnel-passing engineer with a 6-axis arm and side lift, including failed SCARA and step-climbing attempts. -->

Mechanical write-up for the 2025 engineer robot of the Huoxian team, Taiyuan Institute of Technology, by a first-year team member. It covers a low robot that drives through the tunnel, with a 6-axis arm and a separate single-side lift for grabbing gold ore. It relies on 2025 rules.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/3029a4f5b0d74c43897e66a51454daa41760094893035/%E7%AC%AC25%E5%B1%8A%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%A4%A7%E8%B5%9B.docx) · [Forum post](https://bbs.robomaster.com/article/813059) · Huoxian, Taiyuan Institute of Technology · 2025

## Key points

- Robot data: 33 kg with referee system, 596 x 506 x 439 mm folded, 1190 x 854 x 1020 mm extended, 3.5 m/s top speed, ore exchange up to level 4.
- Motors: seven 3508 (chassis and single-side lift), three 2006 (small wrist axes and UWB lift), three P1010B (arm yaw, pitch 1, pitch 2) and one MG6012 for the large roll axis.
- A SCARA arm with GO-8010-6 joint motors and 600 mm reach was tested and dropped. Its lift cable stretched over time, so the arm shook more and more with ore, and repairs meant taking the whole arm off the chassis.
- The 2024 arm was too slow for the 2025 level 4 exchange. The team blames too much chain and belt reduction and poor link lengths, which left the forearm awkward above 800 mm height.
- Pitch 2 is driven through a linkage so its motor sits near the pitch 1 axis. Small flange bearings in the linkage were crushed, so oil-free copper bushings replaced them. Screws also kept loosening; a greased washer and double locked nuts were added. Check this joint before each match.
- The pitch 2 shaft is a 15 x 15 x 1.5 mm steel tube. It wears where the aluminum clamps hold it and develops play; the team expects over 3 months of life and swaps it before leaving for a competition.
- The wrist weighs about 1 kg: 2006 motors, belt reduction (16 to 48 teeth), then 1:1 bevel gears printed in "Future 7000" material, with almost no broken teeth in tests. Air channels are printed into the parts. To limit leaks, the suction cups sit on about 10 wraps of thread seal tape and the M4 screws are taped too.
- Load check: the forearm is 2.35 kg and needs about 9.93 N·m, against 20 N·m rated for the P1010B-111. Simulation of the upper arm gave a safety factor of only about 1.2.
- A step-climbing chassis was also tried, with double-sided belts carrying blocks for the front wheels and a push rod for the rear. It failed because the front shaft twisted too much and the front travel had no margin.
- The final chassis is a crossed frame of two 40 x 15 mm and two 30 x 30 mm aluminum tubes. Bumpers are 15 x 15 x 1 mm steel tube, so impacts do not bend them into the mecanum wheels.
- A separate rack-and-pinion lift on MGN9 rails grabs the central gold ore early in the match. The vertical axis uses two slider blocks because a single block can lose its balls on impact and loosen with wear.
- It also compares six engineer layouts from other schools (2022 and 2023), including Shanghai Jiao Tong, SUSTech, Shenzhen University and Northeastern University, with strengths and weaknesses of each.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
