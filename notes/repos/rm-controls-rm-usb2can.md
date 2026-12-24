# rm_usb2can: USB-to-CAN, UART and DBUS adapter boards for x86 computers (DynamicX)

<!-- source: https://github.com/rm-controls/rm_usb2can -->
<!-- section: electrical/communication -->
<!-- about: USB adapter boards from DynamicX that add CAN, UART and DBUS ports to an Intel NUC or other x86 computer, with Gerbers, BOMs and candleLight-based firmware. -->

Small adapter boards that give an Intel NUC or other x86 onboard computer CAN ports over USB, by team DynamicX. Production Gerbers cover three versions: 2x CAN + UART + DBUS, 4x CAN, and UART + DBUS. Parts tables and compiled firmware are included. Not tied to one robot type.

[Repository](https://github.com/rm-controls/rm_usb2can) · C · DynamicX (Guangdong University of Technology) · license: MIT · last change 2023-08-08

## What you need

- Intel NUC or other x86 computer with a USB port
- Ubuntu 18.04 or 20.04 (tested versions)
- STM32F072CBT6 microcontroller (USB to CAN)
- GL850G USB hub chip (one port to four)
- MAX3051EKA CAN transceiver, 3.3 V, SOT23-8
- STM32CubeProgrammer v2.6.0 for flashing
- Altium Designer 20.0.13 to open the design files
- gcc-arm-none-eabi 8-2019-q3-update, only to compile firmware
- Soldering tools and a multimeter

## Build and run

1. Pick a version in `gerber/` and send its packaged Gerber file to a PCB manufacturer. Check that `bom/` has a table for that version, then solder the parts from it.
2. Before connecting USB, check with a multimeter that neither 5 V nor 3.3 V is shorted to GND. Then plug in: the power LED should light and the PC should detect the USB hub.
3. Get `candleLight.bin` from the repository's `firmware_v1_0` release, or compile it by following the upstream candleLight documentation.
4. To enter DFU mode, remove the BOOT0 pull-down resistor and solder the pull-up. Connect USB, find the STM32 in STM32CubeProgrammer, open the .bin file and click "Download".
5. Remove the BOOT0 pull-up, solder the pull-down back and power the board again to start the firmware.
6. On Ubuntu run `sudo apt-get install -y can-utils net-tools`, then `ifconfig -a` and look for devices with "can" in the name.
7. Start both ports at 1 Mbit/s: `sudo ip link set can0 up type can bitrate 1000000`, then the same command for `can1`.
8. Loopback test: join the two CAN ports with a straight-through cable, run `candump can0` in one terminal and `cansend can1 200#5A5A5A5A5A5A5A5A` in another. can0 should print the 8 bytes.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/rm-controls/rm_usb2can/blob/main/README.md) | English instructions: design notes, assembly, flashing and CAN test |
| [`gerber/`](https://github.com/rm-controls/rm_usb2can/tree/main/gerber) | Manufacturing files for the three board versions; use these to reproduce the pictured boards |
| [`bom/`](https://github.com/rm-controls/rm_usb2can/tree/main/bom) | Parts tables for soldering the boards |
| [`circuit/`](https://github.com/rm-controls/rm_usb2can/tree/main/circuit) | Altium schematic and PCB source of an example circuit, not of the pictured boards |
| [`program/`](https://github.com/rm-controls/rm_usb2can/tree/main/program) | Not described in the README; by its name, probably the firmware |
| [`image/`](https://github.com/rm-controls/rm_usb2can/tree/main/image) | Pictures used in the README |
| [`README_CN.md`](https://github.com/rm-controls/rm_usb2can/blob/main/README_CN.md) | Chinese version of the README with the same content |

## Good to know

- The Altium files in `circuit/` are only an example. Building from them does not give the pictured boards, so changing one of the three production versions may mean redrawing it.
- All three versions are two-layer boards of about 20 x 30 mm.
- The team wants at least two CAN buses per robot so that motor feedback packets arrive complete. This is why a USB hub chip feeds several converters.
- A Schmitt trigger circuit sequences power-up so that the USB devices enumerate in the same order each time.
- Never fit the BOOT0 pull-up and pull-down resistors (R6 and R7 in the schematic) together: this can short the supply to GND. Changing between flashing and running means resoldering.
- Layout rules given: route USB and CAN as differential pairs, keep copper out from under the crystal and its capacitors, and make power tracks wider than 0.3 mm where possible.
- The README gives no measured latency, bus load or packet loss, and no test steps for the UART and DBUS ports.
- The README does not fully match the files: it promises three BOMs but the library index counts two, and it lists `candlelight` and `firmware.bin`, which are not at the top level (`program/` is).
- MIT license. The firmware is based on the separate candleLight project, so check that project's license too. The authors call this research code with no fitness guarantee; last change 2023-08-08.

## Known problems and fixes

- **Is there a prebuilt firmware file for the adapter?** Yes. Download candleLight.bin from release firmware_v1_0: https://github.com/rm-controls/rm_usb2can/releases/download/firmware_v1_0/candleLight.bin ([issue 1](https://github.com/rm-controls/rm_usb2can/issues/1))
- **The parts list (BOM) has many duplicated components, so the board cannot be reproduced from it.** Reported solved in 2022-10. Use the latest circuit files in the repository, not an older copy of the parts list. ([issue 2](https://github.com/rm-controls/rm_usb2can/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
