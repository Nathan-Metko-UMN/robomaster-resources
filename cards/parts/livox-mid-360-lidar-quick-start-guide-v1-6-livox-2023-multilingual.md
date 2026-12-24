# Livox Mid-360 LiDAR Quick Start Guide v1.6 (Livox, 2023, multilingual)

<!-- source: https://github.com/Lain-Ego0/ROBOCON-BRS_robot -->
<!-- section: parts/lidar-imu -->
<!-- about: Official Livox Mid-360 LiDAR quick start guide with an English section covering wiring, default IP, mounting, viewer setup and specifications. -->

Livox's official setup guide for the Mid-360 LiDAR, version 1.6, copyright 2023. It is a manufacturer document, not a team report. Pages 4-11 are already in English; Chinese, Japanese, Korean and German versions follow. This copy sits in a ROBOCON robot dog repository.

[Chinese PDF](https://raw.githubusercontent.com/Lain-Ego0/ROBOCON-BRS_robot/main/3.Document/Module%20Information/Livox_Mid-360_Quick_Start_Guide_multi.pdf) · [Repo](https://github.com/Lain-Ego0/ROBOCON-BRS_robot) · 48 pages · Livox (manufacturer)

## Key points

- Network default: each sensor ships with static IP 192.168.1.1XX, where XX is the last two digits of its serial number. Mask is 255.255.255.0 and gateway 192.168.1.1. Set the computer to 192.168.1.50 for the first direct connection.
- Two sensors on one computer need different static IPs. DHCP through a router is also supported, but the steps for both are in the separate User Manual.
- Power: 9-27 V DC, about 6.5 W at 25 °C. Peak power varies with the environment, so the guide sends you to the User Manual before you size the supply.
- Wiring: one 12-pin M12 A-Code male connector. Pins 1 and 9 are power, 2 and 3 ground, 4-7 Ethernet, 8 pulse per second, 10 GPS input, 11 and 12 reserved outputs. Pins 8, 10, 11 and 12 use 3.3 V LVTTL levels.
- The 1-to-3 splitter cable (Ethernet, power, sync) is not in the box and must be bought separately. Tighten its M12 lock nut with a wrench until no gap remains.
- Mounting: use a metal plate that conducts heat well, such as aluminum alloy, and leave at least 10 mm of free space around the sensor. Keep the shell at or below 80 °C; it warns when hot and shuts down if too hot.
- Field of view is 360° horizontal and -7° to 52° vertical, so it sees very little below its own horizon. Plan height and tilt around that, and keep robot parts out of view.
- Range at 100 klx is 40 m on 10% reflective targets and 70 m on 80% targets. Output is 200,000 points/s at a typical 10 Hz. Random range error (1σ) is at most 2 cm at 10 m and 3 cm at 0.2 m, both measured on an 80% target at 25 °C.
- Close range is weak: returns from 0.1-0.2 m are for reference only, and low-reflectivity, polished, matte or thin objects within 1 m may be missed.
- Body is 65 x 65 x 60 mm, about 265 g, IP67, with four M3 mounting holes and a built-in ICM40609 IMU. Time sync works over PTP v2 (IEEE 1588-2008) or GPS.
- Livox Viewer 2 shows the point cloud on Windows 10 or Ubuntu 18.04 (64-bit). If Windows does not find the sensor, the firewall may be blocking it; the guide says to turn it off and restart the viewer.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | English: disclaimer, box contents, safety and mounting warnings |
| 6 | English: introduction and part names |
| 7 | English: field of view, range diagram, mounting dimensions, point cloud axes |
| 8 | English: M12 pinout and default IP settings |
| 9 | English: computer IP setup, splitter cable, sync wire colors |
| 10-11 | English: Livox Viewer 2 steps, specifications and test-condition notes |
| 12-18 | Chinese version; page 18 has the second half of the specification table |
| 19-26 | Japanese version |
| 27-34 | Korean version |
| 35-42 | German version |
| 43-47 | Compliance, disposal and hazardous substance statements |
| 48 | Copyright and Livox download and support links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
