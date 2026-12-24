# Low-Cost Drone Mechanical Technical Notes, HKUST ENTERPRIZE, RM2024

<!-- source: https://bbs.robomaster.com/article/54086 -->
<!-- section: mechanical/drone -->
<!-- about: Specs, material choices, propeller guard design and failure fixes for HKUST ENTERPRIZE's low-cost 17 mm drone from the 2024 season. -->

Short mechanical write-up of the 17 mm drone that ENTERPRIZE (HKUST) built for the 2024 season and released as a low-cost open-source design. It covers specs, material and motor choices, propeller guards, versions and failures. Check size, weight and guard limits against current rules.

[Chinese Word file](https://bbs-web-static.robomaster.com/bbs-prod/905c4f83b091457dbb2c117588b2799c/%E6%9C%BA%E6%A2%B0%E6%8A%80%E6%9C%AF%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.docx) · [Forum post](https://bbs.robomaster.com/article/54086) · ENTERPRIZE, Hong Kong University of Science and Technology (HKUST) · 2024

## Key points

- Goal: a drone with full propeller guards, a 17 mm shooter and auto-aim for under 7000 (currency not stated, presumably RMB), with small spread at 3-4 m. The team had no usable drone the season before.
- Listed specs: 15.2 kg, 1650 x 1650 x 640 mm, 45-48 V, 800-1200 W, DJI N3 flight controller plus an ICM42688 IMU. Maximum payload is 45 kg, not counting the drone itself; the 60 kg maximum load in the feature list appears to include its own weight.
- Four Hobbywing X8 motors (15.8 kg maximum thrust each) were chosen over the more common X6/X6P (11.8 kg). The reason was the weight of the NUC computer, camera, GM6020 gimbal motors and large magazine.
- Frame: two 2 mm fiberglass plates sandwich the ammo feed and NUC, with the magazine on top and gimbal below. Fiberglass (2-4 mm) was picked for low cost and lower conductivity than carbon fiber; motor arms are 1 mm wall aluminum tube.
- Shooter claims: magazine holds up to 2000 projectiles, 26.5 m/s muzzle speed, up to 26 rounds/s, and 500 rounds fired in testing without a jam. The two-axis gimbal covers yaw 120 degrees clockwise and 240 counterclockwise, pitch 0-60 degrees.
- Separate propeller guards (V1.1, Feb 2024) broke easily and were slow to fit. V2.0 (Apr 2024) used a one-piece guard: 4 mm fiberglass on four sides for wall hits, 2 mm elsewhere to save weight. The team says 42 mm hits at 12 m/s from about 2 m or more do not push the net into a propeller.
- One crash came from the guard bending against a wall until it touched a propeller. The fix was cutting 30 inch propellers down to 27 inch, which also brought motor speed up to the minimum the N3 needs. No accidents followed through the end of competition.
- Guard netting went from 1 cm to 3 cm nylon mesh on the top and sides. Fine mesh kept stray projectiles out but disturbed airflow and risked propeller stall; the pilot found the drone steadier and easier to fly after the V2.1/V2.2 changes.
- Feeder jams twisted the output shaft of the M2006 motor, because the firmware reversed the motor on a jam and the mechanism was too rigid to give. The motor was replaced.
- Jams also deformed a weak section of the feed chain, which then caused more jams at the corner. Clearing debris and reinforcing the chain with zip ties held above 20 rounds/s with no jams through the end of competition.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
