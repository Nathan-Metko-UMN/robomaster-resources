# DJI A3/N3 Flight Controller Reflashing Guide (Harbin Engineering University, 2024)

<!-- source: https://bbs.robomaster.com/article/114683 -->
<!-- section: mechanical/drone -->
<!-- about: Short guide to converting DJI A3 and N3 drone flight controllers between product versions using a virtual machine package, with checks and recovery steps. -->

A 3-page guide by a Harbin Engineering University member, dated December 2024, for switching DJI A3 and N3 drone flight controllers between product versions, such as M600 to standard A3. It relies on a companion virtual machine package. DJI does not support the process.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/10c50fb746604089871957ee3c352367/%E9%A3%9E%E6%8E%A7%E5%88%B7%E6%9C%BA%E6%93%8D%E4%BD%9C%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/114683) · 3 pages · Harbin Engineering University

## Key points

- Coverage: A3, A3 Pro, M600, M600 Pro, A3-AG, A3-AG 2.0 and MG-1S/P/A convert within the A3 family; N3, N3-AG and N3-AG 2.0 within the N3 family. MG-1P units printed AGRAS PRO are not supported.
- Risk: success is not guaranteed, the warranty may be lost, and unstable power, USB or PC operation can ruin the flash. All stored settings are erased, so configure the controller again afterward. The author asks that the package stay among RoboMaster teams and not be used for profit.
- Software: run the supplied virtual machine in the newest VMware Workstation from the official site. The author found old cracked copies connect less reliably and can crash the PC. Install the DJI Assistant 2 edition for every version you will pass through.
- Wiring: connect the main controller, GPS, PMU and LED, plus the external IMU on A3 Pro/M600 Pro only. Do not add an extra IMU or GPS to an N3. Remove Guidance and SDK devices. On M600 units, take the LED module out of its bracket, because the bracket's USB port is not the LED's port.
- Flash mode: short ports M7 and M8 (not the rightmost iESC port), then apply power. Module indicators on with the LED module dark means the controller is in flash mode.
- Flashing: open the VM snapshot for the wanted conversion, attach the controller's USB to the VM and press retry. A slow, even progress bar ending in an 'upgrade failed' message means it finished; a bar that races through and disconnects means it never connected.
- Check: power off, remove the jumper, restart and connect to the physical PC. If only the old version's software detects it, common on AG 2.0 and other high-version A3 units, flash to MG-1S first as a stepping stone, then to the target version.
- The flashed firmware is often a less stable build. Update to the latest release in DJI Assistant 2; if that fails, try other listed versions until one installs, then move to the version you want.
- After a failure, fit the M7-M8 jumper, power up and connect to the physical PC. If a COM port appears, the controller can still be flashed again; if not, the guide considers it damaged.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Supported versions, risks and software setup |
| 2 | Wiring, M7-M8 jumper and flash mode |
| 2-3 | Flashing steps and reading the progress bar |
| 3 | Checks, MG-1S stepping stone, final firmware update and failure recovery |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
