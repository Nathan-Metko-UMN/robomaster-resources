# Zhongling PM/ZP Series Servo Manual (May 2025), from an RM2026 Custom Controller Repo

<!-- source: https://github.com/LTGBLSN/RM2026_eng_follow_arm -->
<!-- section: mechanical/custom-controller -->
<!-- about: Vendor manual for Zhongling PWM and serial bus servos, with wiring, model tables and the full ASCII command set, used in an RM2026 custom controller. -->

Manufacturer handbook from Hangzhou Zhongling Technology for its PWM (PM) and serial bus (ZP) hobby servos. It is not a team report: it sits in the LTGBLSN/RM2026_eng_follow_arm repo, a bus-servo custom controller. File name is dated 250508.

[Chinese PDF](https://raw.githubusercontent.com/LTGBLSN/RM2026_eng_follow_arm/main/%E4%BC%97%E7%81%B5%E8%88%B5%E6%9C%BA%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8C-250508.pdf) · [Repo](https://github.com/LTGBLSN/RM2026_eng_follow_arm) · 28 pages · 2026

## Key points

- Naming: PM means PWM only, ZP means serial bus that also accepts PWM. The number is torque in kg.cm (10 to 80), S is single shaft, D is dual shaft with one passive side, and -C is the magnetic encoder version.
- Only bus servos report angle, voltage and temperature and have stall protection; PWM models have none of these. Angle readback is what makes them usable as joint sensors in a custom controller.
- Supply: most ZP models take 5-8.4 V, ZP60S and ZP80S take 6-12 V, and the magnetic encoder models take 5-12 V and are listed with 360 degrees of travel instead of 270. The text also gives 5-9 V for ZP servos, so check your model.
- Bus: three wires (plus, minus, one half-duplex signal line), 115200 baud by default, up to 255 servos daisy-chained in theory. Baud can be set from 9600 to 1000000.
- Move command is plain ASCII, for example #000P1500T1000! for ID 000, position 1500 (range 500-2500), 1000 ms. Pad ID to 3 digits and position and time to 4. Wrap several commands in { } to send them together.
- For a hand-moved arm, #000PULK! releases torque so the joint can be turned by hand, #000PRAD! reads position and #000PULR! restores torque. #000PCSM! makes the servo power up limp.
- All servos ship as ID 0, so an unconfigured chain moves together. Set each ID alone with #000PID001! before chaining. ID 255 is broadcast.
- #000PMOD1! to #000PMOD8! set the mode: 1-2 servo 270 degrees, 3-4 servo 180 degrees, 5-6 motor for set turns, 7-8 motor for set time. #000PSCK! makes the current position the 1500 center; PSMI / PSMX store the limits. PCLE resets everything, PCLE0 all but the ID.
- Do not power servos from a computer USB port; the maker suggests a 7.4 V LiPo. Tie grounds together if the controller has its own supply, and never add a servo to a live bus.
- Keep working torque near one third of stall torque. PWM models use a 20 ms period with 0.5-2.5 ms pulses, about 0.135 degrees per microsecond on a 270 degree servo.
- The command list has typos, such as the letter O in place of zero and full-width exclamation marks. Type commands by hand in ASCII instead of copying them.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Servo basics, PWM versus bus |
| 6 | PWM model table |
| 7-9 | PWM servo specs and dimensions (mostly images) |
| 10-11 | PWM wiring, timing and warnings |
| 12 | Bus servo model table |
| 13-15 | Bus servo specs and dimensions (mostly images) |
| 16-18 | Bus wiring, parameters, adapter board, warnings |
| 19-22 | Magnetic encoder models, specs and dimensions |
| 23-24 | Magnetic encoder wiring, parameters, warnings |
| 25-27 | Full serial command list |
| 28 | Old to new model names, support |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
