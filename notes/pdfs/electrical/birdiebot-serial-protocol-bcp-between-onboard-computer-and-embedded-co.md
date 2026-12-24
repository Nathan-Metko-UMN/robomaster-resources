# Birdiebot serial protocol (BCP) between onboard computer and embedded controller, 2021

<!-- source: https://github.com/Ligcox/BTP_DM -->
<!-- section: electrical/communication -->
<!-- about: Compact UART protocol from Birdiebot linking the onboard computer to the embedded controller: frame format, check bytes, heartbeat, gimbal, fire and mode commands. -->

Short spec of the UART protocol that Birdiebot (Shanghai University of Engineering Science) used between its BTP&DM vision and decision software and the embedded controller. Copyright 2021, file dated 2022. It is old: it still lists a rail sentry with upper and lower gimbals.

[Chinese PDF](https://raw.githubusercontent.com/Ligcox/BTP_DM/main/doc/%E6%9C%A8%E9%B8%A2%E9%80%9A%E8%AE%AF%E5%8D%8F%E8%AE%AE.pdf) · [Repo](https://github.com/Ligcox/BTP_DM) · 10 pages · Birdiebot (Muyuan), Shanghai University of Engineering Science

## Key points

- Frame layout: header 0xFF, target address, function code, data length, N data bytes, sum check, additional check. Every field except the data is 1 byte, so overhead is 6 bytes. Data is little-endian.
- Two check bytes guard each frame. The sum check adds every byte from the header to the end of the data; the additional check adds up the running sum after each byte. Both keep only the low 8 bits. Page 4 has a short Python version.
- Decimals are sent as scaled integers, for example value x 100, and divided back on the embedded controller. This shortens frames and avoids decoding invalid floats.
- A heartbeat (code 0xAA) goes out every 50 ms by default, alternating 0 and 1. If it stops for a while, the embedded controller should treat the onboard computer as disconnected and react.
- Control frames: gimbal 0x02 sends relative yaw and pitch in degrees, each as a sign byte plus a 16-bit magnitude; barrel 0x04 sends speed and a fire flag; mode 0x06 sends 1 for onboard computer control or 0 for embedded control.
- Check the lengths before copying: the gimbal frame states 4 data bytes, but its listed types add up to 6. The heartbeat and mode frames state 2 bytes but list only one 8-bit type. Compare with the team's code.
- Default baud rate is 500000, and the team advises at least 115200. The receive timeout defaults to 0 (return at once); None waits forever, and other values are seconds.
- On Windows, the team recommends a USB-to-TTL adapter with an FT232 chip and advises against CH340 for reliable data.
- On a Manifold 2-G with Ubuntu 16.04, UART0 is ttyS0 and UART1 is /dev/ttyTHS2. Its nominal 921600 baud is really about 910000, which can break links to other devices with baud error, so choose another rate.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Purpose of the protocol |
| 4 | Frame format, number scaling and check bytes with Python code |
| 5 | Quick start and image input sources |
| 5-6 | Serial port setup on Windows and Manifold/Jetson |
| 6 | Baud rate and timeout |
| 7 | Heartbeat and gimbal frames |
| 8 | Barrel and mode frames |
| 9 | Lookup tables: robot addresses and function codes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
