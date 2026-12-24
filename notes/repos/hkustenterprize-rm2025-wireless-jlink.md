# RM2025 Wireless J-Link: Wi-Fi SWD debug probe on Allwinner V3S, HKUST ENTERPRIZE

<!-- source: https://github.com/hkustenterprize/RM2025-Wireless-JLink -->
<!-- section: electrical/debug-tools -->
<!-- about: Wi-Fi SWD debug probe (41x39x5 mm) from HKUST that shares an onboard J-Link-OB through Allwinner V3S Linux, with board files, SD card image and build guide. -->

A 41x39x5 mm board from HKUST team ENTERPRIZE for flashing and debugging robot controllers over Wi-Fi. Embedded Linux on an Allwinner V3S runs JLinkRemoteServer and shares an onboard J-Link-OB with PCs on the same network. Hardware, SD card image and build guide are published; the SWD pin order is wrong in this version.

[Repository](https://github.com/hkustenterprize/RM2025-Wireless-JLink) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2025 · license: GPL-3.0 · last change 2026-04-14

## What you need

- The custom board: Allwinner V3S, STM32F103CB (J-Link-OB), RTL8723 SDIO Wi-Fi, EA3059 or EA3059C power chip
- TF (microSD) card, 256 MB or larger, any speed
- Linux PC with `dd` to write the card image
- Serial terminal on a PC and a Type-C cable for first setup (CH343 port, 115200 8N1, no flow control)
- Wi-Fi router using WPA-EAP/WPA-PSK, with the PC on the same local network
- 1.25 mm 4-pin SWD cable with wiring that corrects the reversed pin order
- Power over Type-C or XT30 when used on a robot
- PC debug software: Ozone, Keil or STM32CubeIDE
- To rebuild the firmware: Lichee Pi U-Boot (`v3s-current`), mainline Linux kernel, Buildroot 2019.08

## Build and run

1. Flash the STM32F103CB with the J-Link-OB firmware. The file and method are in the team's separate post: https://bbs.robomaster.com/article/760967
2. Unzip `./Firmware/RM2025-WirelessJLink.zip` on Linux, write `RM2025-WirelessJLink.bin` to the TF card with `dd`, and insert the card in the board.
3. Connect the Type-C port marked UART to a PC and open the CH343 serial port at 115200 8N1. Boot is good when `Welcome to ENTERPRIZE buildroot.` appears. Log in as `root`, password `baoqi`.
4. Put your network name and password in the `ssid` and `psk` fields of `/etc/wpa_supplicant.conf`.
5. In `/etc/init.d/wirelessJLinkAutoScript.sh`, uncomment the lines that load `r8723bs.ko`, bring up `wlan0`, run `wpa_supplicant` and `udhcpc`, and start `JLinkRemoteServerCLExe`.
6. Reboot and watch the serial output. The README says the network card ID must be changed by hand before Wi-Fi works. It gives no steps, only advice to search for the error the startup script prints.
7. Once Wi-Fi works, note the IP address in the serial output and wait for `Waiting for client connections`.
8. Check the SWD wiring against the target pin by pin, connect it, then enter the probe's IP address in Ozone or another J-Link tool on the same network.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/hkustenterprize/RM2025-Wireless-JLink/blob/main/README.md) | Specifications, power tree, block diagram, setup steps and known bug (Chinese) |
| `Docs/LinuxCompileGuide.md` | Guide to configuring and building U-Boot, the Linux kernel and Buildroot, with device tree, Wi-Fi driver and JLinkRemoteServer notes |
| `Firmware/RM2025-WirelessJLink.zip` | Full TF card image; its device tree and kernel can be reused |
| [`Hardware/`](https://github.com/hkustenterprize/RM2025-Wireless-JLink/tree/main/Hardware) | Board design files, listed in the index as KiCad |
| [`Images/`](https://github.com/hkustenterprize/RM2025-Wireless-JLink/tree/main/Images) | Image folder; contents not listed individually |
| [`Reference/`](https://github.com/hkustenterprize/RM2025-Wireless-JLink/tree/main/Reference) | Reference material; contents not described in the README |
| [`LICENSE`](https://github.com/hkustenterprize/RM2025-Wireless-JLink/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- Known hardware bug: the SWD connector pin order is the reverse of the common one. Correct the wiring or fix the PCB before ordering.
- The README contradicts itself on the cable: one step says a crossed 1.25 mm 4-pin cable, while the warnings say a same-direction cable or manual rewiring. Verify each pin before applying power.
- Stated wireless range is 5-10 m. On a good network, Ozone can graph 3-4 variables at up to 1 kHz, or watch about 50 values at 5 Hz.
- Wi-Fi modes other than WPA-EAP/WPA-PSK need config changes, and the author saw authentication failures on some routers.
- The probe can run from a target that feeds power back through its SWD port, but the author still recommends a separate supply for stability.
- Only TF card boot is provided. The SPI NOR flash image was still being debugged, and that chip can be left unsoldered. One README line says the firmware and build guide will come later, but the README also points to both in the repository.
- The image ships with a published root password (`baoqi`). Change it before using the probe on a shared network.
- Planned for later versions: lithium battery charging and power, a smaller J-Link circuit, and fewer V3S filter capacitors.
- License is GPL-3.0. The README gives no cost, bill of materials or assembly instructions; check `Hardware/` for these.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
