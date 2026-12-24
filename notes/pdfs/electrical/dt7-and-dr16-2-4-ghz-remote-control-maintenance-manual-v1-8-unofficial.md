# DT7 and DR16 2.4 GHz Remote Control Maintenance Manual V1.8 (unofficial, 2026)

<!-- source: https://bbs.robomaster.com/article/9629 -->
<!-- section: electrical/communication -->
<!-- about: Unofficial manual for installing, flashing, buying used and repairing the DJI DT7 remote and DR16 receiver, updated August 2026. -->

Unofficial guide to installing, flashing, buying used and repairing the DJI DT7 remote and DR16 receiver, by an author at Harbin Engineering University. First issued March 2024; V1.8 is dated 17 August 2026. DJI ended production in January 2016 and support on 1 March 2022.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/1db79ee118e144df99430e3d75d241251786979646018/DJI%20DT7-DR16%E9%81%A5%E6%8E%A7%E7%B3%BB%E7%BB%9F%E7%BB%B4%E6%8A%A4%E6%89%8B%E5%86%8CV1.8.pdf) · [Forum post](https://bbs.robomaster.com/article/9629) · 8 pages · Individual author, Harbin Engineering University · 2026

## Key points

- The author strongly advises against using DT7/DR16 as the only way to control a robot, because its stability and interference resistance no longer suit matches. Suggested setups: video link plus DT7, or video link plus a third-party remote.
- Antenna placement: keep remote and receiver antennas parallel, set the receiver's two antennas 90 degrees apart, and keep them away from metal and carbon fiber. With a conductive shell, mount them outside it. Do not compete with a damaged antenna, including its shield or tip.
- Control can work in testing but degrade once a match starts: the referee system main controller then sends more Wi-Fi traffic in the same 2.4 GHz band. Mount the receiver far from it, and keep operators' phones away with Bluetooth fully off in the settings menu.
- Receiver firmware: a DR16 can be switched between the aircraft and RoboMaster versions, but the manual only describes doing this through the organizers. They stopped accepting flashing requests on 12 September 2026.
- Remote firmware: the DJI Win driver has an expired signature, so some PCs block it. Setting the system date to 2015 allows installation; reset it afterwards. If Windows 10 or 11 still cannot connect, use Windows 7, physical or virtual.
- Used remotes: check the label on the back. NDJ6 takes RoboMaster firmware and is the recommended model. Some DJ6 units lose their radio after flashing, which cannot be predicted from outside, and Phantom 1 era DJ6 units without a bottom USB port are unusable.
- The Phantom 2.4G V4 receiver has the same hardware and bootloader as the DR16 and worked identically once the organizers flashed it, a service that has now ended. V3, V5, 5.8G and 900M versions cannot take the RoboMaster firmware.
- Opening the remote: remove four rear screws, lift the back slightly at the USB port, then slide it down parallel to the front. Lifting it straight off can break the clips near the antenna. An opened or modified remote may fail inspection.
- A blinking green power light on the remote after reassembly points to a wrong or missing internal connector. The manual includes a wiring diagram, corrected in V1.7.
- Remote spares: the dial potentiometer is Murata SV01A103AEA01R00, the switches are generic three-position non-return types, and the antenna shell matches the Phantom 3 S/SE. Stick assemblies are shared with many Phantom, Inspire, Matrice and MG-1 remotes.
- Receiver antenna repair: unsolder the shield, remove the glued antenna and its socket together with hot air at 300-400 °C, clean the board, then solder on a first-generation IPEX socket. Any ordinary 2.4 GHz antenna with that connector fits.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer, version history, warning about relying on DT7/DR16 |
| 3 | Background, antenna placement and interference |
| 3-4 | Firmware flashing and driver problems |
| 4 | Buying used remotes and receivers, receiver wiring diagram |
| 5 | Opening the remote, internal wiring, spare parts |
| 5-6 | DJI models that share stick assemblies |
| 6-7 | Receiver antenna and socket replacement |
| 7 | Parts supplier links (Taobao) |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
