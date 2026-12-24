# Livox Mid-360 LiDAR User Manual (Chinese edition), v1.2, June 2023

<!-- source: https://github.com/Lain-Ego0/ROBOCON-BRS_robot -->
<!-- section: parts/lidar-imu -->
<!-- about: Official Livox Mid-360 LiDAR manual in Chinese: pinout, power, mounting, network setup, IMU position, data format and specs. -->

Livox's own Chinese user manual for the Mid-360 3D LiDAR, version 1.2 from June 2023. It covers wiring, mounting, power, network setup, data output and specs. It is a vendor manual, not a RoboMaster team document; the copy comes from a quadruped robot repository.

[Chinese PDF](https://raw.githubusercontent.com/Lain-Ego0/ROBOCON-BRS_robot/main/3.Document/Module%20Information/Livox_Mid-360_User_Manual_CHS.pdf) · [Repo](https://github.com/Lain-Ego0/ROBOCON-BRS_robot) · 23 pages · Livox (manufacturer)

## Key points

- Power: 9-27 V DC, 12 V recommended, about 6.5 W in steady use. Start-up draws about 18 W for 8 s below 35°C (9 W above), and self-heating from -20 to 0°C can take 14 W for up to 10 min. Size the supply for the peak.
- Voltage spikes above 27 V on the cable, for example when another device on the same supply suddenly loses power, can cause faults or permanent damage. Long cables need a higher source voltage, still within 27 V.
- Field of view is 360° horizontal and -7° to 52° vertical. Range at 10% reflectivity is about 40 m near the bottom of the view and gets shorter toward the top.
- Mounting: four M3 holes, 5 mm deep, plus locating holes. Leave at least 10 mm clear all around and use a flat metal base at least 3 mm thick with 10,000 mm² or more of cooling area. Keep the center of the bottom case at 75°C or less; the unit warns when too hot and stops if severely overheated.
- The LiDAR may be mounted in any direction, but if upside down the mounting surface must be at least 0.5 m above the ground. The body must not carry extra load, and even clear glass in front of the window affects performance.
- Default IP is 192.168.1.1XX, where XX is the last two digits of the serial number, mask 255.255.255.0. Set the PC to 192.168.1.50. Several units need different IPs and a switch; more than three need gigabit gear.
- Output is 200,000 points/s at a typical 10 Hz frame rate over 100BASE-TX Ethernet (UDP). Scanning does not repeat: coverage at 0.1 s is similar to a 32-line spinning LiDAR and nears 70% at 0.5 s.
- The built-in ICM40609 IMU streams at 200 Hz by default. Its axes match the point cloud frame, and it sits at x = 11.0, y = 23.29, z = -44.12 mm in that frame, which is useful for LiDAR-IMU extrinsics.
- Range noise (1 sigma) is up to 2 cm at 10 m and 3 cm at 0.2 m, on 80% reflective targets. The blind zone is 0.1 m, and data from 0.1 to 0.2 m is for reference only. Dark, shiny or thin objects within 1 m may be missed.
- Each point has an 8-bit tag that rates confidence for rain, fog or dust and for points smeared between nearby objects, so bad points can be filtered. A sensitive mode sees dark objects better but adds some noise.
- The M12 12-pin plug carries power, Ethernet, a pulse-per-second input and GPS serial input (3.3 V). Time sync works by PTP or GPS. Livox sells its three-way cable separately and advises it only for testing.
- If Livox Viewer 2 cannot find the LiDAR, check wiring, voltage, subnet and other software using the device, then turn off the firewall. Wireshark can confirm whether UDP packets arrive.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Product overview |
| 5-6 | Scan pattern, coverage and integration time |
| 7 | Parts of the unit |
| 8-9 | M12 connector pinout and three-way cable |
| 10-11 | Field of view, range by angle, mounting rules, dimensions |
| 12-13 | Power supply design, static IP setup, wiring |
| 14-15 | Coordinate frame, status data, point cloud format |
| 16 | Time sync, IMU data and position, tag bits |
| 17 | Working states, modes, Livox Viewer 2 |
| 18 | Livox SDK 2 and protocol |
| 19 | Storage, transport and window cleaning |
| 20 | Troubleshooting |
| 21 | Large dimension drawing |
| 22 | Full specifications and temperature limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
