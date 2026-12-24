# AK80-6 geared motor user guide: wiring, CAN protocol and setup (Luo25177 wheel-legged repo)

<!-- source: https://github.com/Luo25177/wheel-legged -->
<!-- section: embedded/drivers -->
<!-- about: Short guide to the AK80-6 geared motor: 24 V ratings, wiring, CAN command format, sample C code, encoder calibration and CAN ID setup. -->

A 7-page user guide for the AK80-6 brushless motor with built-in reduction gears and FOC driver, stored in the Luo25177 wheel-legged robot repository. It covers wiring, CAN frames, sample C code, serial setup and ratings. The author and season are not stated.

[Chinese PDF](https://raw.githubusercontent.com/Luo25177/wheel-legged/master/ak80-6%E7%94%B5%E6%9C%BA%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/Luo25177/wheel-legged) · 7 pages

## Key points

- Ratings at 24 V: 4.8 Nm rated torque at 8.1 A, 14 Nm stall torque at 24 A, 427 rpm no-load speed at 1 A, 80% peak efficiency, 21 pole pairs, 12-bit positioning.
- Three connectors: a 3-pin serial port (GND, RX, TX) for setup, an XT30 for 24 V power, and a 2-pin CAN port (CAN_H, CAN_L). The signal cables are 200 mm long.
- CAN runs at 1 Mbps with standard 8-byte frames. The motor ID defaults to 1 and the host ID to 0x00.
- The motor needs an enter-control-mode frame before it accepts commands: seven 0xFF bytes, then 0xFC. Ending in 0xFD exits the mode, and 0xFE sets the current position as zero.
- Each command packs position (16 bits), speed, Kp, Kd and torque (12 bits each). The reply carries driver ID, position, speed and a current value that the sample code stores as torque.
- Scaling limits: position +/-95.5 rad, speed +/-30 rad/s, torque +/-18 Nm, Kp 0 to 500, Kd 0 to 5. The +/-18 Nm scale is above the listed 14 Nm stall torque, so do not read it as a rating.
- For pure position, speed or torque control, set that target and send zero for the other two targets. Kp is the position gain and Kd the speed gain, so the matching gain must not be zero. The guide suggests Kd = 0 for pure position and Kp = 0 for pure speed.
- Check the sample C code before use: it declares limits as Kp_MIN and Kd_MIN but uses KP_MIN and KD_MIN. The listed 1 MHz reply rate also looks wrong, since a 1 Mbps bus cannot carry it.
- Serial setup runs at 921600 baud, with sscom as the example tool. Send m for motor mode, c to calibrate the encoder (the motor turns), s for settings and z to set zero. Turn on sscom's option to append a carriage return and newline.
- To change the CAN ID to 2, open settings and send i2 plus Enter; repeat it if the change does not take. A closing workflow says to connect the PC tool before applying power, and that the ID is stored in the driver.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Safety notes, connectors and pin order |
| 2-3 | CAN mode frames, command and reply layout, value ranges |
| 4 | Control loop diagram and how to use Kp and Kd |
| 4-6 | Sample C code for packing and unpacking frames |
| 6 | Serial setup, encoder calibration and CAN ID change |
| 6-7 | Motor ratings at 24 V |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
