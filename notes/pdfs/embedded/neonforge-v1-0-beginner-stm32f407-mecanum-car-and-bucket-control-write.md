# NEONFORGE V1.0: beginner STM32F407 mecanum car and bucket control write-up

<!-- source: https://github.com/cyymoji/NEONFORGEv1.0 -->
<!-- section: embedded/robot-code -->
<!-- about: Beginner's design document for an STM32F407 mecanum car with a PID bucket, with a frank list of 15 faults and fixes. -->

A 24-page design document by a first-time embedded control member for a small campus-contest vehicle, used for 2027-season team selection. It covers the firmware of a four-mecanum-wheel car with a one-axis bucket, and it is not an RMUC or RMUL robot. The code is on GitHub.

[Chinese PDF](https://raw.githubusercontent.com/cyymoji/NEONFORGEv1.0/main/%E8%A3%85%E7%94%B2%E8%BD%A6%E6%96%B9%E6%A1%88%E6%96%87%E6%A1%A3.pdf) · [Repo](https://github.com/cyymoji/NEONFORGEv1.0) · 24 pages · NEONFORGE (campus contest team, Fuzhou University) · 2027

## Key points

- Best used as a lessons-learned example for new members, not as a reference design. The car finished ninth in the campus contest, and the author lists 15 known problems with causes and planned fixes.
- The main controller is an STM32F407VET6 at 168 MHz running bare-metal HAL code without an RTOS. The main loop is empty: a 2 ms TIM6 interrupt runs the bucket PID and safety timeout, and other interrupts handle Bluetooth and encoders.
- The chassis is open loop, with fixed duty of about 45-70% per move. It drifted because the motors were mounted asymmetrically and the gearboxes differed. Uneven left/right duty only helped partly: it still pulled at low speed and went off differently at high speed.
- The bucket is the only closed-loop joint: position PID with Kp 3, Ki 1, Kd 1, a 10-count deadband, integral clamp of 200 and output clamp of 625 out of 999. A minimum duty of 200 overcomes motor stiction but adds slight jitter at the target.
- A planned two-joint arm failed because nobody calculated torque, inertia or reduction ratio before choosing motors, and the motors could not drive both joints. The author now advises a torque calculation with at least 1.5x margin.
- The leftover upper arm got two elastic straws on its end as a last-minute collector. It did pick up the green energy unit from the central resource island, but aiming was manual and repeatability was poor.
- Control came from a phone app through an HC-05 Bluetooth module at 38400 baud, one character per command. It was laggy and sometimes lost bytes. The planned fix is a joystick controller, framed packets with CRC, and DMA with idle-line interrupt and a ring buffer.
- The car stops if no valid command arrives for 1.5 s. The first version has a bug: it resets the timestamp to 0 on timeout, so the stop routine then runs again every 2 ms. A stopped flag fixes it.
- Serial and encoder interrupts were given higher priority than the control loop, which causes timing jitter. The author's fix is to put the control loop first, communication second and encoders third.
- Check the timer settings before copying them. The document claims 500 Hz PWM everywhere, but by its own clock figures (168 MHz on APB2) the same prescaler and period give 1 kHz on TIM1 and TIM11.
- The project builds with CMake presets, Ninja and arm-none-eabi-gcc, and uses about 74 KB flash and 2.7 KB RAM. No step response or speed data was recorded, and the author says so openly.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Feature list, what works and what is only reserved |
| 4-7 | Software layers, peripheral table and interrupt priorities |
| 8-9 | Clock setup and full pin assignment |
| 9-10 | Mecanum drive commands and wheel driver code |
| 10-11 | Encoder reading by timer and by interrupt |
| 11-12 | Bucket position PID: parameters, code and tuning order |
| 13-14 | Straw collector arm, Bluetooth commands and timeout stop |
| 14-15 | Code files, build and flash commands |
| 16-18 | Design options compared, with reasons and costs |
| 19-20 | Table of 15 known problems, causes and fixes |
| 20-21 | Unfinished items and improvement list |
| 21-22 | Contest review and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
