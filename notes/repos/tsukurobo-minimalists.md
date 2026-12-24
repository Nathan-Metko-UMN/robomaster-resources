# Tsukurobo Minimalists: M3508 and M2006 control on Raspberry Pi Pico

<!-- source: https://github.com/tsukurobo/Minimalists -->
<!-- section: embedded/drivers -->
<!-- about: Known problems and fixes from the issue threads of tsukurobo/Minimalists. -->

C++ code for a Japanese Catch Robo contest arm, not a RoboMaster robot. One Pico core drives an M3508 base joint and an M2006 linear axis; the other runs sequencing, sensors and the hand.

[Repository](https://github.com/tsukurobo/Minimalists) · C++ · license: not stated · last change 2026-07-19

## Known problems and fixes

- **Heavy use of double slows the control code on the RP2350** The team notes the RP2350 has only a single-precision FPU, and puts double at about 4x the cost for add, 10x for multiply and tens of times for divide. Use float unless there is a special reason, and put f after number constants in formulas. ([issue 6](https://github.com/tsukurobo/Minimalists/issues/6))
- **Measured radial positions are wrong unless the encoder starts at the right place** Rotation is counted from where the encoder was at power-up. Move the hand to the reference point first (fully in toward the base, then slightly out) and only then start the encoder. Readings show with debug mode INFO and the emergency stop switch off. ([issue 16](https://github.com/tsukurobo/Minimalists/issues/16))
- **Workpiece drops unevenly because the Dynamixel hand turns right after the solenoid release signal** The proposal was a delay between the solenoid release and the hand angle command in the HAND_RELEASE state. Replies say it mostly worked without one, and later that the delay was taking effect. No delay value is given. ([issue 22](https://github.com/tsukurobo/Minimalists/issues/22))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
